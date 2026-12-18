# Day 12 — Exercise 4: scatter plots
# Visualize the association between campaign advertising spend and revenue and inspect an unusually low-performing campaign.
# Practice marker size, color and transparency; correlation alone does not establish causation.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "ad_spend": [
        100, 150, 200, 250, 300,
        350, 400, 450, 500, 550
    ],
    "revenue": [
        550, 620, 890, 790, 1200,
        1350, 850, 1700, 1890, 2050
    ]
}

df = pd.DataFrame(data)
plt.scatter(df["ad_spend"],df["revenue"],alpha=0.8,s=14,color="black")
plt.title("positive correlation between ad_spend and revenue")
plt.xlabel("money spent on ads")
plt.ylabel("revenue ")
plt.show()
