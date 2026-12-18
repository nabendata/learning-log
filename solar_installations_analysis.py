# Pandas mini-project — Solar installation analysis
# Inspect missing values, derive energy yield per unit of capacity, filter active high-yield installations and summarize recorded energy.

import pandas as pd

df = pd.read_csv("solar_installations.csv")
#df.info()
print(df.isna().sum())

df["energy_yield"] = df["energy_kwh"]/df["capacity_kw"]
#print(df["energy_yield"] )
qualifyin_instalation = df[(df["energy_yield"]>3.5) & (df["status"] == "Active")]
print("qualif",qualifyin_instalation)
total_recorded_energie = df["energy_kwh"].sum()
print("total",total_recorded_energie)
avg_energie_prod = df["energy_kwh"].mean()
print(f"avg recorded energy : {avg_energie_prod : .2f} ")
avg_eng_yield = df["energy_yield"].mean()
print(f"avg energie yield ,{avg_eng_yield : .2f}")
print(qualifyin_instalation[["city","energy_yield"]])
