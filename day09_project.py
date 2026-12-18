# Day 9 — Mini-project: regional sales reporting
# Join orders with deduplicated customers and products, validate lookup cardinality, and separate orders with missing lookup data.
# Calculate revenue and profit for valid orders, aggregate by region and export regional_report.csv.

import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer_id": [1, 2, 1, 3, 4, 2, 5, 3],
    "product_id": ["P1", "P2", "P3", "P1", "P2", "P3", "P1", "P4"],
    "quantity": [2, 1, 3, 1, 2, 2, 1, 1]
})

customers = pd.DataFrame({
    "customer_id": [1, 2, 2, 3, 4],
    "region": ["Berlin", "Hamburg", "Hamburg", "Munich", "Berlin"]
})

products = pd.DataFrame({
    "product_id": ["P1", "P2", "P3"],
    "price": [100, 200, 50],
    "cost": [60, 120, 30]
})
customers_copy = customers.copy()
customers=customers.drop_duplicates()
#print(customers)
order_cust = pd.merge(orders , customers ,on="customer_id",how="left",validate="m:1")
#print(order_cust)
order_cust_prod = pd.merge(order_cust,products ,on="product_id",how="left",validate="m:1")
#print(order_cust_prod)
#this mask is either region or price or cost is messing
invalid_orders = order_cust_prod[(order_cust_prod["region"].isna()+ order_cust_prod["price"].isna()+ order_cust_prod["cost"].isna()) != 0]
valid_orders = order_cust_prod[(order_cust_prod["region"].isna()+ order_cust_prod["price"].isna()+ order_cust_prod["cost"].isna()) == 0]
print(invalid_orders)
#print(valid_orders)
valid_orders["revenue"] = valid_orders["quantity"] * valid_orders["price"]
valid_orders["profit"] = valid_orders["quantity"]*(valid_orders["price"]-valid_orders["cost"])
print(valid_orders , "valid orders :" ,len(valid_orders))
regional_report = valid_orders.groupby("region").agg(order_count =("revenue","count"),total_revenue = ("revenue","sum"),total_profit = ("profit","sum")).sort_values("total_profit",ascending=False)
print(regional_report)
regional_report.to_csv("regional_report.csv" )
