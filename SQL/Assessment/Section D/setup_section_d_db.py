import random
import sqlite3

random.seed(42)

conn = sqlite3.connect("orders.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS food_delivery_orders")
cursor.execute("""
CREATE TABLE food_delivery_orders (
    order_id INTEGER PRIMARY KEY,
    restaurant_name TEXT NOT NULL,
    category TEXT NOT NULL,
    order_value REAL NOT NULL,
    rating REAL NOT NULL,
    delivery_time_mins REAL NOT NULL
)
""")

restaurants = [
    ("Spice Route", "North Indian", 10),
    ("Biryani House", "Biryani", 10),
    ("Pizza Corner", "Pizza", 10),
    ("Wok Express", "Chinese", 10),
    ("Burger Barn", "Fast Food", 8),
    ("Sweet Treats", "Desserts", 7),
    ("Dosa Plaza", "South Indian", 3),   # < 5 orders (filtered out by HAVING)
    ("Chai & Snacks", "Cafe", 2),        # < 5 orders (filtered out by HAVING)
]

rows = []
order_id = 1
for name, cat, count in restaurants:
    for _ in range(count):
        order_value = round(random.uniform(180, 680), 2)
        rating = round(random.uniform(3.4, 5.0), 1)
        delivery_mins = round(random.uniform(18, 52), 1)
        rows.append((order_id, name, cat, order_value, rating, delivery_mins))
        order_id += 1

cursor.executemany(
    "INSERT INTO food_delivery_orders VALUES (?, ?, ?, ?, ?, ?)",
    rows,
)
conn.commit()
conn.close()
print(f"Created orders.db with {len(rows)} rows.")
