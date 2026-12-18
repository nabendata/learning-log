# Day 7 — Duplicate transaction handling
# Count full-row and transaction-ID duplicates, keep the last record per transaction ID, and summarize the cleaned amounts.

import pandas as pd

df = pd.read_csv("transactions.csv")
print("duplicated rows" , df.duplicated().sum())
a = df.duplicated(subset=["transaction_id"]).sum()
print("duplicates based only on transaction_id",a)
cleaned_df = df.drop_duplicates(subset= ["transaction_id"] ,keep="last")
print(cleaned_df)
print(len(cleaned_df["transaction_id"]))
print(cleaned_df["amount"].sum())