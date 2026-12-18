# Day 8 — Retail profitability analysis
# Derive profit, aggregate results by region and sales channel, calculate regional profit shares and identify top-profit records.

import pandas as pd

df = pd.read_csv("retail_performance.csv")

df["profit"] = df["revenue"] - df["cost"]

total = df["profit"].sum()
total_revenue = df.groupby("region")["revenue"].sum()
region_total = df.groupby("region")["profit"].transform("sum")
average_profit = df.groupby("region")["profit"].mean()
average_profit = round(average_profit,2)
order_count = df.groupby("region")["revenue"].count()

print(total_revenue ,region_total ,average_profit ,order_count)
regional_profit = df.groupby("region").agg("sum").sort_values("profit" , ascending=False)
print(regional_profit)


print(df.groupby(["region" ,"channel"])["profit"].sum())
print(df["profit"]/region_total * 100)
print(df.nlargest(2 , "profit"))