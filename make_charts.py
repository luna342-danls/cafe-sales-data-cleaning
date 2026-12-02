import os
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("charts", exist_ok=True)
conn = sqlite3.connect("data/cafe.db")

# Chart 1: revenue by item
item = pd.read_sql_query(
    """SELECT Item, SUM("Total Spent") AS revenue
       FROM sales WHERE Item != 'Unknown'
       GROUP BY Item ORDER BY revenue""", conn)
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(item["Item"], item["revenue"])
ax.set_title("Revenue by item (rows with a known item)")
ax.set_xlabel("Revenue")
plt.tight_layout()
plt.savefig("charts/revenue_by_item.png", dpi=150)
plt.close()

# Chart 2: monthly revenue
month = pd.read_sql_query(
    """SELECT strftime('%Y-%m', "Transaction Date") AS month,
              SUM("Total Spent") AS revenue
       FROM sales WHERE "Transaction Date" IS NOT NULL
       GROUP BY month ORDER BY month""", conn)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(month["month"], month["revenue"], marker="o")
ax.set_title("Monthly revenue, 2023")
ax.set_ylabel("Revenue")
ax.set_ylim(0, month["revenue"].max() * 1.15)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_revenue.png", dpi=150)
plt.close()

# Chart 3: data quality, before vs after cleaning
rep = pd.read_csv("data_quality_report.csv", index_col=0)
fig, ax = plt.subplots(figsize=(9, 5))
rep[["pct_missing_before", "pct_missing_after"]].plot.barh(ax=ax)
ax.set_title("Missing or invalid values, before vs after cleaning")
ax.set_xlabel("% of rows")
ax.legend(["Before", "After"])
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("charts/data_quality_before_after.png", dpi=150)
plt.close()

conn.close()
print("Charts saved in the charts/ folder")