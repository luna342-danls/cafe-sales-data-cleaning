
"""
Cleans the dirty cafe sales dataset.
Input:  data/dirty_cafe_sales.csv  (from Kaggle, not included in this repo)
Output: data/cleaned_cafe_sales.csv
Rule: no values are invented. Missing numbers are recovered only when they
can be calculated exactly from the other values in the same row.
"""

import pandas as pd
import numpy as np

RAW = "data/dirty_cafe_sales.csv"
OUT = "data/cleaned_cafe_sales.csv"

df = pd.read_csv(RAW)
report = {}
report["rows_raw"] = len(df)

# 1. Remove extra spaces
df = df.apply(lambda s: s.str.strip())

# 2. Count placeholder values before replacing them
report["placeholder_values_total"] = int(df.isin(["ERROR", "UNKNOWN", ""]).sum().sum())

# 3. Turn placeholders into real missing values
df = df.replace(["ERROR", "UNKNOWN", ""], np.nan)

# 4. Duplicates
report["duplicate_transaction_ids"] = int(df["Transaction ID"].duplicated().sum())
df = df.drop_duplicates(subset="Transaction ID")

# 5. Fix data types
for col in ["Quantity", "Price Per Unit", "Total Spent"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], errors="coerce")

q, p, t = "Quantity", "Price Per Unit", "Total Spent"

# 6. Check that totals make sense
full = df.dropna(subset=[q, p, t])
report["rows_where_total_is_wrong"] = int(((full[q] * full[p] - full[t]).abs() > 0.01).sum())



# 7. Recover missing numbers from the other two


m = df[t].isna() & df[q].notna() & df[p].notna()
df.loc[m, t] = df.loc[m, q] * df.loc[m, p]
report["total_recovered"] = int(m.sum())

m = df[p].isna() & df[t].notna() & df[q].notna() & (df[q] > 0)
df.loc[m, p] = df.loc[m, t] / df.loc[m, q]
report["price_recovered"] = int(m.sum())

m = df[q].isna() & df[t].notna() & df[p].notna() & (df[p] > 0)
df.loc[m, q] = df.loc[m, t] / df.loc[m, p]
report["quantity_recovered"] = int(m.sum())


# Recover missing Item from the price, only where the price belongs to one item
known = df.dropna(subset=["Item", p])
items_per_price = known.groupby(p)["Item"].nunique()
unique_prices = items_per_price[items_per_price == 1].index
price_to_item = known[known[p].isin(unique_prices)].groupby(p)["Item"].first()

m = df["Item"].isna() & df[p].isin(price_to_item.index)
df.loc[m, "Item"] = df.loc[m, p].map(price_to_item)
report["item_recovered"] = int(m.sum())


# 8. Text columns: keep the rows, label unknowns clearly
for col in ["Item", "Payment Method", "Location"]:
    df[col] = df[col].fillna("Unknown")

# 9. Final report
report["rows_clean"] = len(df)
report["still_missing_quantity"] = int(df[q].isna().sum())
report["still_missing_price"] = int(df[p].isna().sum())
report["still_missing_total"] = int(df[t].isna().sum())
report["still_missing_date"] = int(df["Transaction Date"].isna().sum())

df.to_csv(OUT, index=False)
for k, v in report.items():
    print(k, ":", v)