import pandas as pd

products = [
    {"product": "Laptop", "price": 899},
    {"product": "Monitor", "price": 249},
    {"product": "Keyboard", "price": 79}
]
df = pd.DataFrame(products)
print(df)
print(df.shape)
print(df.columns)
print(df.dtypes)