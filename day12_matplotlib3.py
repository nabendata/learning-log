# Day 12 — Exercise 5: subplots
# Compare monthly revenue and expenses with line charts, calculate profit and color loss months differently in a second subplot.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "revenue": [12000, 13500, 11800, 15200, 16900, 18100],
    "expenses": [9200, 9800, 12300, 11000, 12700, 13200]
}

df = pd.DataFrame(data)
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

df["profit"]= -df["expenses"]+df["revenue"]
axes[0].plot(df["month"],df["revenue"], label = "revenue")
axes[0].plot(df["month"],df["expenses"],label ="expenses")
colors = ["red" if profit <0 else "green" for profit in df["profit"]]
axes[1].bar(df["month"],df["profit"],color=colors)
axes[0].set_title("revenue and expenses per month")
axes[0].set_xlabel("Months")
axes[0].set_ylabel("currency")
axes[0].legend(["revenue","expenses"])
axes[1].set_title("profit per month")
axes[1].set_xlabel("Months")
axes[1].set_ylabel("currency")
fig.tight_layout()
plt.show()
