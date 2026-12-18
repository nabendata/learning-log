# Day 9 — Join validation and duplicates
# Detect the risk of duplicate customer keys, deduplicate lookup records, validate a many-to-one merge and compare amount totals.

import pandas as pd

orders = pd.DataFrame({
    "order_id": [201, 202, 203, 204],
    "customer_id": [1, 2, 2, 3],
    "amount": [100, 150, 200, 50]
})

customers = pd.DataFrame({
    "customer_id": [1, 2, 2, 3],
    "name": ["Anna", "Omar", "Omar", "Julia"]
})

# customers = pd.DataFrame({
#     "customer_id": [1, 2, 3],
#     "name": ["Anna", "Omar", "Julia"]
# })

# left_join_df = pd.merge(orders , customers , on ="customer_id",how="left", validate="m:1")
# print(left_join_df)
# print(orders["amount"].sum())
# print(left_join_df["amount"].sum())
# #Omar now has 4 orders

cleaned_customers = customers.drop_duplicates()
left_join_df = pd.merge(orders , cleaned_customers , on ="customer_id",how="left", validate="m:1")
print(left_join_df)
print(orders["amount"].sum())
print(left_join_df["amount"].sum())
