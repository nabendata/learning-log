# Day 11 — NumPy arrays and vectorization
# Inspect array shape, dimensions, size and dtype, convert Wh to kWh and calculate costs with a fixed energy price.

import numpy as np

energy_consumption = [
    [1200, 1500, 1100, 1400],
    [900, 1000, 950, 1150],
    [1800, 1600, 2000, 1900]
]

array = np.array(energy_consumption)
print(array.shape , array.ndim , array.size , array.dtype)
energy_kwh = array / 1000
print(energy_kwh)
cost = energy_kwh * 0.4
cost = cost.round(2)
print(cost)