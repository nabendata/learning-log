# Day 12 — Mini-project: restaurant performance dashboard
# Aggregate synthetic restaurant data by week and branch, visualize revenue, expenses, profits and waiting times in four subplots.
# Investigate the relationship between orders and waiting times and export the dashboard as a PNG.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "week": [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4],
    "branch": ["Berlin", "Hamburg", "Leipzig"] * 4,
    "orders": [
        320, 280, 210, 350, 300, 230,
        390, 310, 250, 420, 340, 270
    ],
    "revenue": [
        4800, 4200, 3150, 5250, 4500, 3450,
        5850, 4650, 3750, 6300, 5100, 4050
    ],
    "expenses": [
        3900, 3500, 3300, 4200, 3700, 3200,
        4500, 3900, 3400, 4700, 4100, 3500
    ],
    "avg_wait_min": [
        8, 7, 5, 9, 8, 6, 12, 8, 7, 14, 10, 7
    ]
}

df = pd.DataFrame(data)
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
df["profit"] = df["revenue"]-df["expenses"]
print(df)
weekly = df.groupby("week")[["revenue","expenses"]].sum()
branchly = df.groupby("branch")["profit"].sum()
branchly = branchly.sort_values(ascending=False)
print(branchly.sum())

axes[0,0].plot(weekly.index,weekly["revenue"])
axes[0,0].plot(weekly.index,weekly["expenses"])

axes[0, 0].set_xticks([1, 2, 3, 4])
colors =["green" if profit == branchly.max() else "blue" for profit in branchly]
bars = axes[0,1].bar(branchly.index,branchly.values, color = colors)
axes[0, 1].bar_label(bars)
axes[1,0].hist(df["avg_wait_min"], bins=[4, 6, 8, 10, 12, 14, 16], edgecolor="black",color="teal")
axes[1,1].scatter(df["orders"],df["avg_wait_min"])
fig.suptitle("Restaurant Performance Dashboard")
fig.tight_layout()
# Dashboard title
fig.suptitle("Restaurant Performance Dashboard", fontsize=18)

# Weekly revenue and expenses
axes[0, 0].set_title("Weekly Revenue vs. Expenses")
axes[0, 0].set_xlabel("Week")
axes[0, 0].set_ylabel("Amount (€)")
axes[0, 0].set_xticks(weekly.index)
axes[0, 0].legend(["Revenue", "Expenses"])

# Profit by branch
axes[0, 1].set_title("Total Profit by Branch")
axes[0, 1].set_xlabel("Branch")
axes[0, 1].set_ylabel("Profit (€)")

# Waiting time distribution
axes[1, 0].set_title("Distribution of Average Waiting Times")
axes[1, 0].set_xlabel("Average Waiting Time (minutes)")
axes[1, 0].set_ylabel("Number of Branch-Week Records")

# Orders vs. waiting time
axes[1, 1].set_title("Orders vs. Average Waiting Time")
axes[1, 1].set_xlabel("Number of Orders")
axes[1, 1].set_ylabel("Average Waiting Time (minutes)")

fig.tight_layout()
fig.savefig("restaurant_dashboard.png", dpi=150)
plt.show()
