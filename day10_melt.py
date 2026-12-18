# Day 10 — Reshaping headcount records
# Convert monthly department headcounts from wide to long format, aggregate by month and pivot the data back.

import pandas as pd

data = {
    "department": ["IT", "Finance", "HR"],
    "January": [45, 28, 16],
    "February": [48, 30, 17],
    "March": [51, 29, 18]
}

df = pd.DataFrame(data)

report = df.melt(
    id_vars="department",
    value_vars=[
        "January",
        "February",
        "March"
    ],
    var_name="month",
    value_name="headcount"
)
print("-----------------------------")
print(report)
print(report.groupby("month")["headcount"].sum())
report = report.reset_index()
print(report.pivot(
    index="department",
    columns="month",
    values="headcount"
    ))