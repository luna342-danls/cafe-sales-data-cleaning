import pandas as pd

df = pd.read_csv("data/dirty_cafe_sales.csv")

print(df.shape)
print(df.head(10))
print(df.info())
print(df.isna().sum())

for col in df.select_dtypes(include="object").columns:
    print("\n", col)
    print(df[col].value_counts(dropna=False).head(10))