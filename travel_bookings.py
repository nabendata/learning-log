# Pandas exercise — Travel booking aggregation
# Practice grouped revenue summaries by destination and transport, then use transform to calculate booking-level shares of destination revenue.

import pandas as pd

df = pd.read_csv("travel_bookings.csv")
# total_revenue = df.groupby("destination")["revenue"].sum()
# avg_revenue = df.groupby("destination")["revenue"].mean()
# num_bookings = df.groupby("destination").size()
# total_revenue_trans = df.groupby("transport")["revenue"].sum()

# print(total_revenue)
# print(avg_revenue)
# print(num_bookings)
# print(total_revenue_trans)

destination_report= df.groupby("destination").agg(
    total_revenue=("revenue", "sum"),
    average_revenue=("revenue", "mean"),
    highest_bookin=("revenue","max"),
    lowest_booking=("revenue","min"),
    booking_count=("revenue","count")
).round(2)

# print(destination_report)
# print(destination_report.sort_values("total_revenue", ascending=False)["total_revenue"])
# print(destination_report.nlargest(2 ,"average_revenue")["average_revenue"])
# print(destination_report.nsmallest(1,"total_revenue")["total_revenue"])

print(df.groupby(["destination", "transport"]).agg(
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
    booking_count=("revenue", "count")
))

df["destination_total"] = df.groupby("destination")["revenue"].transform("sum")
df["revenue_share %"] = df["revenue"] / df["destination_total"] *100
df["revenue_share %"] = df["revenue_share %"].round(2)

print(df)