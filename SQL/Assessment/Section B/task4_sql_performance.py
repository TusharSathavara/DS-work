import random
import sqlite3
import pandas as pd

random.seed(42)

conn = sqlite3.connect("food_delivery.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS restaurants")

cursor.execute("""
CREATE TABLE restaurants (
    restaurant_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    restaurant_id INTEGER NOT NULL,
    order_value REAL NOT NULL,
    delivery_time_mins REAL NOT NULL,
    rating REAL NOT NULL,
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
)
""")

restaurants_data = [
    (1, "Spice Route", "North Indian", "Ahmedabad"),
    (2, "Biryani House", "Biryani", "Surat"),
    (3, "Pizza Corner", "Pizza", "Vadodara"),
    (4, "Wok Express", "Chinese", "Ahmedabad"),
    (5, "Burger Barn", "Fast Food", "Rajkot"),
    (6, "Sweet Treats", "Desserts", "Surat"),
    (7, "Dosa Plaza", "South Indian", "Ahmedabad"),
    (8, "Tandoor Junction", "North Indian", "Vadodara"),
    (9, "Kathiyawadi Kitchen", "Gujarati", "Rajkot"),
    (10, "Chai & Snacks", "Cafe", "Surat"),
]
cursor.executemany("INSERT INTO restaurants VALUES (?, ?, ?, ?)", restaurants_data)

orders_data = []
for order_id in range(1, 41):
    rest_id = random.randint(1, 10)
    order_value = round(random.uniform(150, 750), 2)
    delivery_mins = round(random.uniform(18, 58), 1)
    rating = round(random.uniform(3.2, 5.0), 1)
    orders_data.append((order_id, rest_id, order_value, delivery_mins, rating))

cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders_data)
conn.commit()

query = """
SELECT
    r.restaurant_id,
    r.name AS restaurant_name,
    r.category,
    r.city,
    COUNT(o.order_id) AS total_orders,
    ROUND(COALESCE(SUM(o.order_value), 0), 2) AS total_revenue,
    ROUND(AVG(o.rating), 2) AS avg_rating
FROM restaurants r
LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id
GROUP BY r.restaurant_id, r.name, r.category, r.city
"""

df = pd.read_sql_query(query, conn)
df["revenue_rank"] = df["total_revenue"].rank(ascending=False, method="min").astype(int)
df = df.sort_values("revenue_rank", ascending=True).reset_index(drop=True)

print("Full Restaurant Performance Report:")
print(df.to_string(index=False))

print("\nTop 5 Restaurants by Total Revenue:")
print(df.head(5).to_string(index=False))

df.to_csv("restaurant_performance_report.csv", index=False)
conn.close()
print("\nExported restaurant_performance_report.csv successfully.")
