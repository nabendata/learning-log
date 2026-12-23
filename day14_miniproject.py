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
