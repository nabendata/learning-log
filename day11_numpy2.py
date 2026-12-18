# Day 11 — Indexing, aggregation, masking and broadcasting
# Select rows, columns and slices; aggregate along axes and filter consumption values with Boolean masks.
# Apply variable energy prices by broadcasting and calculate costs per machine and overall.

import numpy as np

energy_consumption = [
    [1200, 1500, 1100, 1400],
    [900, 1000, 950, 1150],
    [1800, 1600, 2000, 1900]
]

arr = np.array(energy_consumption)
print(arr[1,:])
print(arr[:,2])
print(arr[2,3])
print("4----------------------")
print(arr[:,0:2])
print("5----------------------")
print(arr[1:,2:])

print("===============================")
print(arr.sum())
print(arr.sum(axis = 1))
print(arr.sum(axis = 0))
print(arr.mean(axis = 1))
print(arr.max(axis = 0))

print("===============================")
mask = arr > 1500
print(arr[mask])
print(arr[mask].size)
print(mask.sum(axis = 1))
mask2 = (arr >= 1000) & (arr <= 1500)
print(arr[mask2])

print("broadcastin  ö===============================")
prices = np.array([0.20, 0.40, 0.60, 0.80])

energy_kwh = arr / 1000
cost = energy_kwh * prices
print(cost)
print(cost.sum(axis = 1))
print(cost.sum())