import numpy as np
import pandas as pd

np.random.seed(42)
n = 50000

delivery_times = np.random.lognormal(mean=3.4, sigma=0.35, size=n).round(1)
missing_idx = np.random.choice(n, size=int(0.14 * n), replace=False)
delivery_times[missing_idx] = np.nan

ratings = np.random.choice([3.5, 4.0, 4.2, 4.5, 4.8], size=n).astype(object)
str_idx = np.random.choice(n, size=5000, replace=False)
ratings[str_idx] = [str(r) for r in ratings[str_idx]]

df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "delivery_time_mins": delivery_times,
    "customer_rating": ratings,
})

print("Before cleaning:")
print("  customer_rating dtype:", df["customer_rating"].dtype)
print("  delivery_time_mins missing:", df["delivery_time_mins"].isna().sum())

df["customer_rating"] = pd.to_numeric(
    df["customer_rating"].astype(str).str.strip(), errors="coerce"
).astype("float64")

median_time = df["delivery_time_mins"].median()
df["delivery_time_mins"] = df["delivery_time_mins"].fillna(median_time)

print("\nAfter cleaning:")
print("  customer_rating dtype:", df["customer_rating"].dtype)
print("  delivery_time_mins median used:", median_time)
print("  delivery_time_mins missing:", df["delivery_time_mins"].isna().sum())