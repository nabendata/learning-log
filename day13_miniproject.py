import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "shipment_id": list(range(1001, 1017)),
    "distance_km": [
        12, 18, 24, 16, 30, 22, 10, 35,
        28, 14, 20, 26, 32, 15, 19, 25
    ],
    "delivery_min": [
        35, 42, 51, 39, 65, 48, 31, 72,
        58, 37, 44, 55, 68, 40, 43, 210
    ],
    "parcel_weight_kg": [
        2.1, 3.5, 4.2, 1.8, 5.1, 3.0, 1.2, 4.8,
        None, 2.4, 3.1, 4.0, 5.5, 2.0, 2.7, 3.6
    ]
}

df = pd.DataFrame(data)

# print(df[["distance_km","delivery_min","parcel_weight_kg"]].describe())
# print(df[["distance_km","delivery_min","parcel_weight_kg"]].isna().sum()/len(df) * 100)
# #len(df)!=0
# print(df["delivery_min"].mean(),df["delivery_min"].median())
# #210 too hight delivery time
# deliv_time = df[(df["delivery_min"] > df["delivery_min"].quantile(0.25)) & (df["delivery_min"] < df["delivery_min"].quantile(0.75))]
# # print(deliv_time.mean().round(2))
# # print(df["delivery_min"].quantile(0.75))

q1 = df["delivery_min"].quantile(0.25)
q3 = df["delivery_min"].quantile(0.75)
iqr = q3 - q1
# print(iqr)
lower_bond = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

mask = (df["delivery_min"]>=lower_bond) & (df["delivery_min"]<=upper_bound)
#print(df.loc[mask])
#print(df.loc[~mask])

# # print(df.loc[mask ,"delivery_min"].mean())
# # fig, axes = plt.subplots(1, 2, figsize=(11, 4),sharey=True)
# # axes[0].boxplot(df["delivery_min"])
# # axes[1].boxplot(df.loc[mask,"delivery_min"])
# # axes[0].set_xlabel("all dataset")
# # axes[1].set_xlabel("without outlayer")
# # fig.tight_layout()
# # plt.show()
# # print(df["delivery_min"].median() - df.loc[mask ,"delivery_min"].median())

# matrix = df[["distance_km", "delivery_min", "parcel_weight_kg"]].corr()
# fig, axes = plt.subplots(1, 2, figsize=(11, 4),sharey=True, layout="constrained")
# matrix2 = df.loc[mask,["distance_km", "delivery_min", "parcel_weight_kg"]] .corr()
# im = axes[0].imshow(matrix, cmap="coolwarm", vmin=-1, vmax=1)
# axes[1].imshow(matrix2, cmap="coolwarm", vmin=-1, vmax=1)
# fig.colorbar(im, ax=axes)
# axes[0].set_xticks(range(3), matrix.columns, rotation=30)
# axes[0].set_yticks(range(3), matrix.index)
# axes[1].set_xticks(range(3), matrix2.columns, rotation=30)
# axes[1].set_yticks(range(3), matrix2.index)
# plt.show()
# print(matrix.round(3))
# print(matrix2.round(3))

print(len(df[df["delivery_min"]<=60])/len(df)*100)
print(sum(df.loc[mask,"delivery_min"]<=60)/len(df.loc[mask,"delivery_min"])*100)
df1 = df.loc[mask].dropna()
print(sum(df1["delivery_min"]<=60)/len(df1["delivery_min"])*100)

