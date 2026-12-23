import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("day14_ecommerce.csv")

copy = df.copy()
print(df["order_id"].duplicated().sum())
df=df.drop_duplicates()
print(df.isna().sum())
print(df[df["region"].isna()]["revenue"].sum())
df["region"] = df["region"].fillna("Unknown")
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date")
df = df.sort_index()
print("=========================")
print(df["revenue"].sum())
df["year"] = df.index.year
df["month"] = df.index.month
df["week"] = df.index.isocalendar().week
df["weekday"] = df.index.day_name()
#print(df)
daily_revenue = df["revenue"].resample("D").sum()
weekly_revenue = df["revenue"].resample("W").sum()
monthly_revenue = df["revenue"].resample("MS").sum()
pct_growth = monthly_revenue.pct_change()*100
print("=========================")
print(pct_growth.idxmax()) 
print(monthly_revenue.idxmax())
print(monthly_revenue.idxmin())
day3 = daily_revenue.rolling(window=30).mean().round(2)
day7 = daily_revenue.rolling(window=7).mean().round(2)
weekday_revenue = df.groupby("weekday")["revenue"].sum()
print(weekday_revenue)

weekend_avg = daily_revenue[daily_revenue.index.dayofweek.isin([5,6])].mean()
weekday_avg = daily_revenue[daily_revenue.index.dayofweek.isin([0,1,2,3,4])].mean()
print(weekend_avg)
print(weekday_avg)
print(daily_revenue.nlargest(5))