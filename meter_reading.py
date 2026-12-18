# Pandas exercise — Numeric data conversion
# Convert meter consumption and reading counts to numeric types, coerce invalid values to missing, and summarize valid consumption.

import pandas as pd

df = pd.read_csv("meter_readings.csv")

copy = df.copy()
copy["consumption_kwh"] = pd.to_numeric(copy["consumption_kwh"],errors="coerce")
copy["reading_count"] = pd.to_numeric(copy["reading_count"],errors="coerce")
copy["reading_count"] = copy["reading_count"].astype("Int64")
print(copy)
print(copy.isna().sum())
print("total consuption", copy["consumption_kwh"].sum())