import pandas as pd
df = pd.read_csv("data/cleaned_cafe_sales.csv")
known = df[df["Item"] != "Unknown"]
print(known.groupby("Item")["Price Per Unit"].agg(["min", "max", "nunique"]))
print(known.groupby("Price Per Unit")["Item"].unique())