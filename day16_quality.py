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


condition = [
    ~df["receipt_id"].str.fullmatch(r"R[0-9]{3}", na=False),
    ~df["day"].isin(["Thur", "Fri", "Sat", "Sun"]),
    ~df["service"].isin(["Lunch","Dinner"]),
    ~df["guests"].isin([1,2,3,4,5,6,7,8,9,10,11,12]) ,
    ~(df["bill_usd"] > 0),
    ~(df["tip_usd"]>= 0)
]

choices = ["bad_id" , "bad_day","bad_service","bad_guests",
           "bad_bill","bad_tip"]

df["reason"] = np.select(condition , choices , default="OK")
print(df["reason"].value_counts())