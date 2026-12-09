import numpy as np

np.random.seed(42)
orders = np.random.randint(150, 600, size=30)
revenue = orders * np.random.uniform(220, 320, size=30)

mean_orders = np.mean(orders)
std_orders = np.std(orders)
surge_mask = orders > (mean_orders + 1.5 * std_orders)

print(f"Mean daily orders: {mean_orders:.2f}")
print(f"Std daily orders:  {std_orders:.2f}")
print(f"Surge threshold:   {mean_orders + 1.5 * std_orders:.2f}")
print(f"Surge days count:  {np.sum(surge_mask)}")
print(f"Surge days orders: {orders[surge_mask]}")
print(f"Surge total rev:   {np.sum(revenue[surge_mask]):.2f}")