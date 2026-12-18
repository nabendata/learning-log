# Day 12 — Exercise 1: line charts
# Visualize daily parcel deliveries with a labeled line chart, circular markers and horizontal grid lines.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "deliveries": [124, 138, 131, 156, 172, 149, 118]
}

df = pd.DataFrame(data)
plt.plot(df["day"],df["deliveries"], marker="o")
plt.title("Daily parcel deliveries")
plt.xlabel("Days")
plt.ylabel("Parcels delivered")
plt.grid(axis = "y")
plt.show()