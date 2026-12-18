# Day 12 — Exercise 3: histograms
# Investigate the distribution of parcel delivery times using explicit ten-minute bins and customized bar styling.

import pandas as pd
import matplotlib.pyplot as plt

delivery_times = [
    18, 22, 25, 27, 29,
    30, 31, 33, 34, 35,
    36, 37, 38, 42, 44,
    46, 48, 53, 57, 65
]
df=pd.DataFrame(delivery_times)
plt.hist(df, bins=[10,20,30,40,50,60,70], edgecolor="black",color="purple")
plt.title("my first histogram")
plt.show()