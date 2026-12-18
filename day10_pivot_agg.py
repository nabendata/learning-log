# Day 10 — Pivot tables and crosstabs
# Calculate profit by region and channel with totals, create a regional order-status percentage table, and compare return rates.

import pandas as pd

data = {
    "region": [
        "North", "North", "North",
        "South", "South", "South", "South"
    ],
    "channel": [
        "Online", "Online", "Store",
        "Online", "Store", "Store", "Partner"
    ],
    "revenue": [
        1200, 800, 1500, 1000, 700, 1300, 500
    ],
    "cost": [
        700, 500, 900, 600, 400, 800, 300
    ],
    "status": [
        "Completed", "Returned", "Completed",
        "Completed", "Returned", "Completed",
        "Completed"
    ]
}



df = pd.DataFrame(data)
df["profit"] = df["revenue"]- df["cost"]

pivot = df.pivot_table(
    index= "region",
    columns="channel",
    values="profit",
    fill_value=0,
    aggfunc="sum",
    margins=True,
    margins_name="All"
)
print(pivot)

report = pd.crosstab(
    df["region"],
    df["status"],
    normalize="index"
)

report = report * 100
report = report.round(2)
print(report)

# report = pd.crosstab(
#     df["region"],
#     df["status"],
#     normalize="columns"
# )

# report = report * 100
# report = report.round(2)
# print(report)

# report = pd.crosstab(
#     df["region"],
#     df["status"],
#     normalize="all"
# )

# report = report * 100
# report = report.round(2)
# print(report)

# report = pd.crosstab(
#     df["region"],
#     df["status"],
# )

# report = report.round(2)
# print(report)

highest_region = report["Returned"].idxmax()
print(highest_region)

difference = report["Returned"].max() - report["Returned"].min()

print(round(difference, 2))