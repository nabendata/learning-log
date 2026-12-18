# Day 12 — Exercise 2: bar charts
# Sort warehouse order volumes, highlight the top warehouse, and annotate bars with order counts.

import matplotlib.pyplot as plt
import pandas as pd

data = {
    "warehouse": ["Berlin", "Hamburg", "Leipzig", "Munich", "Cologne"],
    "orders": [480, 615, 390, 540, 455]
}

df = pd.DataFrame(data)
df = df.sort_values("orders",ascending=False)
bar_colors = ['tab:green', 'tab:blue', 'tab:blue', 'tab:blue','tab:blue']

bar_object = plt.bar(df["warehouse"],df["orders"],color=bar_colors)
plt.ylabel("Weekly orders by warehouse")
plt.xlabel("City")
plt.bar_label(bar_object)
plt.title("orders by warehouse")
#df.idxmax() 
plt.show()