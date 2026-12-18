# Day 11 — Mini-project: solar energy performance analysis
# Calculate production by site and day, identify the highest-producing site and compute revenue using daily prices.
# Reshape site targets for broadcasting and count below-target days per site.

import numpy as np 

sites = np.array(["Berlin", "Hamburg", "Munich", "Leipzig"])

production = np.array([
    [80, 95, 110, 100, 115],
    [130, 145, 140, 155, 150],
    [60, 75, 70, 85, 90],
    [100, 110, 105, 125, 120]
])

targets = np.array([100, 140, 80, 110])

prices = np.array([0.20, 0.25, 0.20, 0.30, 0.25])

print(production.sum(axis = 1))
prod_day = production.sum(axis = 0)
print(prod_day)
highst_prod_site = production.sum(axis = 1).argmax()
print(sites[highst_prod_site])
revenue_site_day = production * prices
print(revenue_site_day.sum(axis = 1))
print(revenue_site_day.sum())
print(production.shape)
print(targets.shape)
targets2 = targets.reshape(-1,1)
mask = production < targets2
print(mask.sum(axis = 1))
