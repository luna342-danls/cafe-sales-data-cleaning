import sqlite3
import pandas as pd

df = pd.read_csv("data/cleaned_cafe_sales.csv")
conn = sqlite3.connect("data/cafe.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

queries = {
    "Revenue by item": """
        SELECT Item, ROUND(SUM("Total Spent"), 2) AS revenue, COUNT(*) AS orders
        FROM sales WHERE Item != 'Unknown'
        GROUP BY Item ORDER BY revenue DESC;""",
    "Takeaway vs in-store": """
        SELECT Location, ROUND(SUM("Total Spent"), 2) AS revenue, COUNT(*) AS orders
        FROM sales WHERE Location != 'Unknown'
        GROUP BY Location;""",
    "Revenue by payment method": """
        SELECT "Payment Method", ROUND(SUM("Total Spent"), 2) AS revenue
        FROM sales WHERE "Payment Method" != 'Unknown'
        GROUP BY "Payment Method" ORDER BY revenue DESC;""",
    "Monthly revenue": """
        SELECT strftime('%Y-%m', "Transaction Date") AS month,
               ROUND(SUM("Total Spent"), 2) AS revenue
        FROM sales WHERE "Transaction Date" IS NOT NULL
        GROUP BY month ORDER BY month;""",
}

for name, q in queries.items():
    print("\n==", name, "==")
    print(pd.read_sql_query(q, conn))
conn.close()