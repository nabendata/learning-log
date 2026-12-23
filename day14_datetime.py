import pandas as pd

df = pd.DataFrame({
    "date": ["2026-01-05", "2026-01-18", "2026-02-10",
             "2026-02-25", "2026-03-12"],
    "revenue": [1200, 1800, 1500, 2200, 3000]
})

df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["weekday"] = df["date"].dt.day_name()

print(df.dtypes)
df["is_weekend"] = ((df["weekday"] == "Sunday" )| (df["weekday"] == "Saturday") )
print(df)
print(df[df["month"]== 2])
print(df.groupby("month")["revenue"].sum())

df = df.set_index("date")
print(df)
print(df.groupby(["month"])["revenue"].sum())
print(df.groupby(["month"])["revenue"].mean())
weekly = df["revenue"].resample("W").sum()
print(weekly)
quarter = df["revenue"].resample("QS").sum()
print(quarter)
monthly = df["revenue"].resample("MS").sum()
print(monthly.idxmax())
monthly = df["revenue"].resample("MS").sum()

growth = monthly.pct_change() * 100
growth = growth.round(2)
print("===================================")
#print(growth.values)
df2 = {"revenue":monthly,"growth_pct":growth}
df2=pd.DataFrame(df2)
print(df2["growth_pct"].idxmax().month_name())
print(df2[df2["growth_pct"]<0])
print("===================================")

