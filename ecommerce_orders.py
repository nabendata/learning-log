import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("day13_ecommerce_orders.csv")
mask = df.isna().sum()
print(df.groupby("region").count())
print(df.groupby("category").count())