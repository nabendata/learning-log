# Day 10 — Mini-project: multidimensional sales reports
# Calculate regional performance, build a region-channel profitability matrix and normalized transaction-status crosstab.
# Convert the profit matrix to long format and export the four reporting tables.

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
        "Completed", "Returned", "Completed", "Completed"
    ]
}

df = pd.DataFrame(data)

print(df)
df["profit"] = df["revenue"] - df["cost"]

regional = df.groupby("region")[["revenue","cost","profit"]].sum()
Profitability_matrix = df.pivot_table(
    index= "region",
    columns="channel",
    values="profit",
    aggfunc="sum",
    fill_value= 0,
    margins=True
)
Transaction_quality = pd.crosstab(
    df["region"],
    df["status"],
    normalize="index"
)
Transaction_quality = Transaction_quality * 100
Transaction_quality = Transaction_quality.round(2)
print(Transaction_quality)


print("-----------------------------------")
print(Profitability_matrix)
matrix = Profitability_matrix.reset_index()
matrix = matrix[matrix["region"] != "All"]
print("-----------------------------------")

print(matrix)
long_report = matrix.melt(
    id_vars="region",
    value_vars=["Online","Partner","Store"],
    value_name="profit"
)

regional.to_csv("regional_summary.csv")
Profitability_matrix.to_csv("profit_matrix.csv")
Transaction_quality.to_csv("transaction_quality.csv")
long_report.to_csv("long_format_profit.csv")