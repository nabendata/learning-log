import pandas as pd

df = pd.read_csv("inventory.csv")
cleaned_df = df.copy()

cleaned_df["product_name"] = cleaned_df["product_name"].str.strip().str.title()
cleaned_df["category"] = cleaned_df["category"].str.lower().str.strip()
cleaned_df["supplier_code"] = cleaned_df["supplier_code"].str.upper().str.replace("-","").str.strip()
print(cleaned_df)