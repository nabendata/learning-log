import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=14),
    "revenue": [120, 250, 180, 400, 350, 600, 150,
                200, 450, 300, 700, 500, 350, 800]
})

df = df.set_index("date")
day3 = df["revenue"].rolling(window=3).mean().round(2)
day7 = df["revenue"].rolling(window=7).mean().round(2)
pct_growth = df["revenue"].pct_change()*100
print(pct_growth)
print(pct_growth.idxmax())

plt.plot(df.index,df["revenue"],label = "revenue" )
plt.plot(df.index,day3 , label = "3-day moving average")
plt.plot(df.index,day7 ,label = "7-day moving average")
plt.xlabel("days")
plt.title("Daily Revenue and Moving Averages")
plt.ylabel("Revenue (€)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()