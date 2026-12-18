# Day 2 — Mini-project: restaurant sales analyzer
# Calculate product revenue, total revenue and units sold; identify best sellers and highest-revenue products.
# Report above-threshold products and each product's percentage contribution to revenue.

products = [
    {"name": "Burger", "price": 12.5, "quantity": 85},
    {"name": "Fries", "price": 4.5, "quantity": 120},
    {"name": "Cola", "price": 3.0, "quantity": 95},
    {"name": "Chicken", "price": 10.0, "quantity": 60},
    {"name": "Milkshake", "price": 6.5, "quantity": 45},
    {"name": "Salad", "price": 8.0, "quantity": 25}
]

for product in products :
    product["revenue"]= product["price"]*product["quantity"]

total_revenue = 0
for product in products :
    total_revenue += product["revenue"]
print("total revenue :",total_revenue)

item_sold = 0
for product in products :
    item_sold += product["quantity"]
print("total number of items sold :",item_sold)

best_selling_product = ""
bigest_quantity = 0
for product in products :
    if product["quantity"]>bigest_quantity :
        best_selling_product = product["name"]
        bigest_quantity = product["quantity"]
print("best selling product", best_selling_product , bigest_quantity)

Highest_revenue_product = ""
highest_revenue =0
for product in products :
    if product["revenue"]>highest_revenue :
        highest_revenue = product["revenue"]
        Highest_revenue_product = product["name"]
print("Highest revenue product",Highest_revenue_product,highest_revenue)

print("average product revenue :",total_revenue/len(products))

high_performing_products=[]
for product in products :
    if product["revenue"] > 500:
        high_performing_products.append(product["name"])
print("High-performing product", ", ".join(high_performing_products))

print("Revenue contribution:")
for product in products :
    print(product["name"], ": ", product["revenue"]/total_revenue*100 , "%")
    