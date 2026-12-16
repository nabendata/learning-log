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
Profitability_matrix = df.pivot_table(
    index= "region",
    columns="channel",
    values="profit",
    aggfunc="sum",
    fill_value= 0,
)
print(Profitability_matrix)
df = Profitability_matrix.reset_index()
print(df.melt(
    id_vars="region",
    value_vars=["Online","Partner","Store"]
))