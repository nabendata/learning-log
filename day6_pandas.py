# Day 6 — Pandas shipment analysis
# Load shipment data from CSV, filter rows using Boolean conditions, calculate shipping costs and summarize delivery statistics.

import pandas as pd

# products = [
#     {"product": "Laptop", "price": 899},
#     {"product": "Monitor", "price": 249},
#     {"product": "Keyboard", "price": 79}
# ]
# df = pd.DataFrame(products)
# print(df)
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
df = pd.read_csv("day6_pandas2.csv")
# print(df.head(3))
# print(df.tail(3))
# df.info()
# print(df.isna())
# print(df.isna().sum())

# print(df.tail(2))
# print(df.shape)

print(df[df["status"] == "Delivered"])
print(df[df["delivery_days"]>2])
print(df[(df["weight_kg"]>10) & (df["status"] == "Delivered")])

df["shipping_cost"]=df["weight_kg"]*1.5 + 4
print(df[["shipment_id","city","shipping_cost"]])

total_shipping_cost = df["shipping_cost"].sum()
avg_shipping_cost = df["shipping_cost"].mean()
min_shipping_cost = df["shipping_cost"].min()
max_shipping_cost = df["shipping_cost"].max()
non_missing_shipping_cost = df["shipping_cost"].count()
avg_delivery_time = df["delivery_days"].mean()
print(df.describe())

print(total_shipping_cost ,avg_shipping_cost, min_shipping_cost ,max_shipping_cost ,non_missing_shipping_cost , avg_delivery_time)
print(f"avg shipping cost {avg_shipping_cost : .2f} €")