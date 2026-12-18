# Day 8 — Mini-project: e-commerce data quality pipeline
# Deduplicate orders, standardize text, convert numeric fields and validate units, prices, regions and statuses.
# Separate accepted and rejected records, reconcile row counts, summarize completed sales and export both tables.

import pandas as pd

df = pd.read_csv("ecommerce_data.csv")

ori_df = df.copy()
df = df.drop_duplicates(subset=["order_id"] ,keep="last")
df["region"] = df["region"].str.strip().str.lower()
df["status"] = df["status"].str.strip().str.lower()
df["unit_price"] = pd.to_numeric(df["unit_price"],errors="coerce")
df["units"] = pd.to_numeric(df["units"],errors="coerce")
df["units"] = df["units"].astype("Int64")

valid_units = (df["units"]> 0) & (df["units"].notna()) 
valid_status = df["status"].isin(["completed","cancelled","pending"])
valid_region = df["region"].isin(["north","south","east","west"])
valid_price = (df["unit_price"]> 0) & (df["unit_price"].notna()) 

valid_mask = ((valid_price & valid_status) & (valid_region & valid_units)).fillna(False)
valid_df = df[valid_mask].copy()
rejected_df = df[~valid_mask].copy()
print(df[valid_mask])
print(df[~valid_mask])

valid_df["order_value"] = valid_df["units"]  * valid_df["unit_price"]
print(valid_df)
completed_df = valid_df[valid_df["status"] == "completed"]
print(completed_df)

print("original records",len(ori_df))
print("removed duplicates",len(ori_df)- len(df))
print("records after deduplication",len(df))
print("valid records",len(valid_df))
print("rejected records",len(rejected_df))
print("completed orders",len(completed_df))
print("total completed order revenue",completed_df["order_value"].sum())
print("avg comp ordr val",completed_df["order_value"].mean())
valid_df.to_csv("cleaned_orders.csv",index=False)
rejected_df.to_csv("rejected_order.csv",index=False)