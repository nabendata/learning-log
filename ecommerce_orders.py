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
