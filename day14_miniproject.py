import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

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
day30 = daily_revenue.rolling(window=30).mean().round(2)
day7 = daily_revenue.rolling(window=7).mean().round(2)
weekday_revenue = df.groupby("weekday")["revenue"].sum()
print(weekday_revenue)

weekend_avg = daily_revenue[daily_revenue.index.dayofweek.isin([5,6])].mean()
weekday_avg = daily_revenue[daily_revenue.index.dayofweek.isin([0,1,2,3,4])].mean()
print(weekend_avg)
print(weekday_avg)
print(daily_revenue.nlargest(5))
print(df)
fig, axes = plt.subplots(2, 2, figsize=(16, 10))
print(pct_growth)

axes[0,0].plot(daily_revenue.index,daily_revenue,label="daily revenue", alpha = 0.4)
axes[0,0].plot(day30.index ,day30 , label="30-day MA",linewidth=2 )
axes[0,0].plot(day7.index ,day7, color = "red", label="7-day MA",linewidth=2)
axes[0,0].set_title("Daily revenue trends")
axes[0,0].set_xlabel("time")
axes[0,0].set_ylabel("Amount (€)")
axes[0,0].set_xticks(monthly_revenue.index)
axes[0,0].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
axes[0,0].legend()
max = monthly_revenue.max()
colors1 = ["green" if x == max else "blue" for x in monthly_revenue]
bars = axes[0,1].bar(monthly_revenue.index ,monthly_revenue.values,width=20 , color = colors1)
axes[0,1].bar_label(bars ,fontsize = 8)
axes[0,1].set_title("monthly revenue")
axes[0,1].set_xlabel("Months")
axes[0,1].set_ylabel("Amount (€)")
axes[0,1].set_xticks(monthly_revenue.index)
axes[0,1].xaxis.set_major_formatter(mdates.DateFormatter("%b"))

growth = pct_growth.dropna()
colors = ["green" if x >= 0 else "red" for x in growth.values]
for month, value, color in zip(growth.index, growth.values, colors):
    print(month.strftime("%b"), round(value, 2), color)
axes[1,0].bar(growth.index ,growth.values,width=20,color=colors)
axes[1,0].axhline(0, color="black", linewidth=0.8)
axes[1,0].set_title("Monthly growth")
axes[1,0].set_xlabel("Months")
axes[1,0].set_ylabel("change %")
axes[1,0].set_xticks(pct_growth.index)
axes[1,0].xaxis.set_major_formatter(mdates.DateFormatter("%b"))

weekday_avg = daily_revenue.groupby(daily_revenue.index.dayofweek).mean()
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
axes[1,1].bar(days, weekday_avg.values)
axes[1,1].set_title("Revenue by weekday")
axes[1,1].set_xlabel("day")
axes[1,1].set_ylabel("revenue avg")
axes[1,1].set_xticks(days)
for ax in axes.flat:
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
fig.suptitle(
    "E-Commerce Revenue Analysis | 2026",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0, 1, 0.95], h_pad=3)
plt.savefig("day14_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()