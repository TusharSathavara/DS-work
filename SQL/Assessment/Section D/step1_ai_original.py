import os
import sqlite3
import matplotlib.pyplot as plt
import pandas as pd

DB_PATH = "orders.db"

if not os.path.exists(DB_PATH):
    print("Error: Database file not found.")
    exit()

conn = sqlite3.connect(DB_PATH)

# Bug 1: HAVING placed before GROUP BY
query = """
SELECT
    restaurant_name,
    AVG(rating) AS avg_rating,
    SUM(order_value) AS total_revenue,
    COUNT(*) AS order_count
FROM food_delivery_orders
HAVING COUNT(*) >= 5
GROUP BY restaurant_name
ORDER BY avg_rating DESC
LIMIT 3;
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Bug 2: Integer division (//) truncates percentage to whole numbers / zero
df["revenue_share_pct"] = (df["total_revenue"] // df["total_revenue"].sum()) * 100

# Bug 3: No empty-DataFrame guard and missing axis labels
plt.barh(df["restaurant_name"], df["avg_rating"])
for i, v in enumerate(df["revenue_share_pct"]):
    plt.text(df["avg_rating"].iloc[i], i, f"{v}%")
plt.savefig("top3_restaurants_rating.png")
