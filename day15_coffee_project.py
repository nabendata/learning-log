import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import timedelta


df = pd.read_csv("day15_coffee_orders.csv")
df["order_date"]=pd.to_datetime(df["order_date"])
df=df.sort_values(["customer_id","order_date"], ascending=True)
df["order_number"]=df.groupby("customer_id").cumcount()+1
df["previous_oder_date"]=df.groupby("customer_id")["order_date"].shift(1)
#print(df["days_since_previous"].isna().sum())
df["days_since_previous"]=df["order_date"]-df["previous_oder_date"]


print(df)