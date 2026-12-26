import pandas as pd
import numpy as np


raw = pd.read_csv(
    "day16_import.csv",
    dtype=str,
    keep_default_na=False
)
raw["source_row"]=range(1, len(raw) + 1)
df=raw.copy()
df["receipt_id"]=df["receipt_id"].str.strip().str.upper()
df["day"]=df["day"].str.strip().str.title()
df["service"]=df["service"].str.strip().str.title()
df["guests"]=pd.to_numeric(df["guests"],errors="coerce")
df["bill_usd"]=pd.to_numeric(df["bill_usd"],errors="coerce")
df["tip_usd"]=pd.to_numeric(df["tip_usd"],errors="coerce")

print(raw)