# Day 9 — Outer joins and unmatched keys
# Merge employee and department data using different key names, validate cardinality and inspect unmatched rows on each side.

import pandas as pd

employees = pd.DataFrame({
    "employee_id": [101, 102, 103, 104],
    "department_code": ["IT", "HR", "FIN", "OPS"]
})

departments = pd.DataFrame({
    "dept_id": ["IT", "HR", "FIN", "MKT"],
    "budget": [90000, 50000, 70000, 60000]
})

outer_join_df = pd.merge(employees , departments ,left_on="department_code" ,right_on="dept_id",how="outer",indicator=True , validate="m:1")
print(outer_join_df)
mask = outer_join_df.groupby("_merge")
print(mask.size())

print(outer_join_df[outer_join_df["_merge"]=="left_only"])
print(outer_join_df[outer_join_df["_merge"]=="right_only"])