import numpy as np

np.random.seed(42)

daily_orders = np.random.randint(100, 801, size=30)
daily_revenue = np.random.uniform(5000, 50000, size=30).round(2)

total_orders = np.sum(daily_orders)
total_revenue = np.sum(daily_revenue)
mean_orders = np.mean(daily_orders)
std_orders = np.std(daily_orders)
highest_rev_day = int(np.argmax(daily_revenue))

print(f"Total Orders (30 days): {total_orders}")
print(f"Total Revenue (30 days): INR {total_revenue:,.2f}")
print(f"Mean Daily Orders: {mean_orders:.2f}")
print(f"Std Dev Daily Orders: {std_orders:.2f}")
print(f"Highest Single-Day Revenue Day Index: {highest_rev_day} (Day {highest_rev_day + 1}, INR {daily_revenue[highest_rev_day]:,.2f})")

peak_mask = daily_orders > (mean_orders + std_orders)
peak_count = int(np.sum(peak_mask))
peak_revenue = float(np.sum(daily_revenue[peak_mask]))

print(f"\nPeak Days (orders > mean + 1 std): {peak_count}")
print(f"Peak Days Orders: {daily_orders[peak_mask]}")
print(f"Peak Days Combined Revenue: INR {peak_revenue:,.2f}")

weekly_matrix = daily_orders.reshape(5, 6)
weekly_totals = np.sum(weekly_matrix, axis=1)
print("\n5x6 Weekly Order Totals (axis=1):")
for idx, w_total in enumerate(weekly_totals, start=1):
    print(f"  Block {idx}: {w_total} orders")
