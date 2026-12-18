# Day 7 — Missing-value handling
# Separate rated support tickets, estimate missing resolution hours with the median and retain the original table for comparison.

import pandas as pd

df = pd.read_csv("support_tickets.csv")

rated_tickets = df.dropna(subset=["customer_rating"])
median = df["resolution_hours"].median()
estimated_tickets = df.fillna({"resolution_hours" : median})
print(rated_tickets , estimated_tickets)
print(df)
