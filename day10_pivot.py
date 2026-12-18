# Day 10 — Pivoting energy production
# Reshape city and energy-source production records into a wide-format comparison table and reset the index.

import pandas as pd

data = {
    "city": [
        "Berlin", "Berlin",
        "Hamburg", "Hamburg",
        "Munich", "Munich"
    ],
    "source": [
        "Solar", "Wind",
        "Solar", "Wind",
        "Solar", "Wind"
    ],
    "production": [
        140, 220,
        110, 310,
        250, 90
    ]
}

df = pd.DataFrame(data)
pivot = df.pivot(
    index="city",
    columns="source",
    values="production"
)

print(pivot)
pivot = pivot.reset_index()
print(pivot)