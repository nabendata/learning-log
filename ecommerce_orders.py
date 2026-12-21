import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("day13_ecommerce_orders.csv")
data = df.copy()
df = df.drop_duplicates()
mask = df.isna().sum()
print(df.groupby("region").count())
print(df.groupby("category").count())
print(df.head())
df["region"]=df["region"].str.strip().str.title()
print(df.groupby("region").count())
df["category"]=df["category"].str.strip().str.title()
print(df.groupby("category").count())
#print(df.describe())

invalid_ratings = ((df["customer_rating"]>5) | (df["customer_rating"]<1))
invalid_discounts = ((df["discount_pct"]>100) | (df["discount_pct"]<0))

df.loc[invalid_ratings,"customer_rating"]= np.nan
df.loc[invalid_discounts,"discount_pct"]= np.nan

print(df[invalid_ratings])
print(df[invalid_discounts])

def detect_outliers(series):
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)
    return ((series < lower_bound) | (series > upper_bound))
print(" =======================================================")

print(len(df[detect_outliers(df["order_value"])]))
print(" =======================================================")
print(len(df[detect_outliers(df["delivery_days"])]))
print(" =======================================================")
print(" =======================================================")


print(df["order_value"].sum())
print(df.groupby("region")["order_value"].sum().idxmax())
print(df.groupby("category")["order_value"].sum().idxmax())
print((df["delivery_days"]<=3).mean()*100)
late_orders = df[df["delivery_days"]>3]
print(late_orders.groupby("region").size().idxmax())
print((late_orders.groupby("region").size()/df.groupby("region").size()*100).idxmax())
print(df["delivery_days"].corr(df["customer_rating"]))
#negative corr
print(df["order_value"].corr(df["discount_pct"]))
#no corr in question 8
#the late delivery_days for west

fig, axes = plt.subplots(2, 2, figsize=(11, 8))

region_revenue = df.groupby("region")["order_value"].sum()
region_revenue = region_revenue.sort_values(ascending=False)

category_revenue = df.groupby("category")["order_value"].sum()
category_revenue =category_revenue.sort_values(ascending=False)

bars1 = axes[0,0].bar(category_revenue.index,category_revenue.values, color = "green")
axes[0, 0].bar_label(bars1)

bars = axes[0,1].bar(region_revenue.index,region_revenue.values, color = "blue")
axes[0, 1].bar_label(bars)
# axes[1,0].hist(df["avg_wait_min"], bins=[4, 6, 8, 10, 12, 14, 16], edgecolor="black",color="teal")
axes[1,1].hist(df["order_value"])
fig.suptitle("Ecom Performance Dashboard")
fig.tight_layout()
# Dashboard title
fig.suptitle("Ecom Performance Dashboard", fontsize=18)

# Weekly revenue and expenses
axes[0, 0].set_title("revenue per category")
axes[0, 0].set_xlabel("category")
axes[0, 0].set_ylabel("Amount (€)")
axes[0, 0].set_xticks(category_revenue.index)

# Profit by branch
axes[0, 1].set_title("Total Profit by region")
axes[0, 1].set_xlabel("region")
axes[0, 1].set_ylabel("Profit (€)")

# Waiting time distribution
axes[1, 0].set_title("still empty")
axes[1, 0].set_xlabel(".........")
axes[1, 0].set_ylabel(".....")

# Orders vs. waiting time
axes[1, 1].set_title("number of ordera vs order value")
axes[1, 1].set_xlabel("value in €")
axes[1, 1].set_ylabel("number of orders")

fig.tight_layout()
fig.savefig("ecom_dashboard.png", dpi=150)
plt.show()

