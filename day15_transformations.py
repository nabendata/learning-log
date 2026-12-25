import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv("day14_ecommerce.csv")

shipping_fees = {
    "Electronics": 6.90,
    "Home": 5.50,
    "Fashion": 3.90,
    "Sports": 4.50
}
df=df.drop_duplicates()
shipping_cost=df["category"].map(shipping_fees)
result = df.assign(shipping_cost = shipping_cost,
                   after_shipping=df["revenue"]-shipping_cost)
total_shipping_cost=result["shipping_cost"].sum()
remaining_revenue= result["after_shipping"].sum()
relativ_shipping_cost=result.groupby("category")["shipping_cost"].sum()
remaining_revenue_category =result.groupby("category")["revenue"].sum()
#print(result)
#print((relativ_shipping_cost/remaining_revenue_category*100).round(2).sort_values(ascending=False))
result["date"] = pd.to_datetime(result["date"])
result["month"]=result["date"].dt.to_period("M")
var = result.groupby(["category","month"])["revenue"].transform("sum")
result = result.assign(category_month_revenue = var ,
                       order_share_pct = result["revenue"]/var * 100)
result=result[["order_id", "category", "month", "revenue", "category_month_revenue", "order_share_pct"]]
print(result.nlargest(5,"order_share_pct").round({"order_share_pct" : 2}))
