# Day 9 — Inner and left joins
# Combine orders with customer information, compare join behavior, and identify orders with missing customer matches.

import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "customer_id": [1, 2, 1, 4, 5],
    "amount": [120, 80, 200, 60, 150]
})

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "name": ["Anna", "Omar", "Julia", "David"],
    "city": ["Berlin", "Hamburg", "Munich", "Cologne"]
})

print(pd.merge(orders ,customers , on="customer_id",how="inner"))
left_join_df = pd.merge(orders ,customers , on="customer_id",how="left")
print(left_join_df)
print(left_join_df[left_join_df["name"].isna()])
