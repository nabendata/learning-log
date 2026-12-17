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


