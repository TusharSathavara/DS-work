import numpy as np
import pandas as pd

np.random.seed(42)

restaurants = [
    "Spice Route", "Biryani House", "Pizza Corner",
    "Wok Express", "Burger Barn", "Sweet Treats"
]
categories = {
    "Spice Route": "North Indian",
    "Biryani House": "Biryani",
    "Pizza Corner": "Pizza",
    "Wok Express": "Chinese",
    "Burger Barn": "Fast Food",
    "Sweet Treats": "Desserts",
}

n = 25
chosen_rest = np.random.choice(restaurants, size=n)
df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "customer_name": [f"Customer_{i:02d}" for i in range(1, n + 1)],
    "restaurant_name": chosen_rest,
    "category": [categories[r] for r in chosen_rest],
    "delivery_time_mins": np.random.randint(20, 56, size=n).astype(float),
    "order_value": np.random.randint(180, 650, size=n).astype(float),
    "rating": np.round(np.random.uniform(3.2, 4.9, size=n), 1),
})

# Introduce 2 outliers in order_value
df.loc[3, "order_value"] = 2450.0
df.loc[15, "order_value"] = 3100.0

# Introduce at least 4 missing values across numeric and categorical columns
df.loc[1, "delivery_time_mins"] = np.nan
df.loc[7, "delivery_time_mins"] = np.nan
df.loc[4, "order_value"] = np.nan
df.loc[9, "rating"] = np.nan
df.loc[12, "category"] = np.nan
df.loc[18, "category"] = np.nan

# Introduce 3 duplicate rows
df = pd.concat([df, df.iloc[[0, 5, 10]]], ignore_index=True)

print("Null count BEFORE filling:")
print(df.isna().sum())

df["delivery_time_mins"] = df["delivery_time_mins"].fillna(df["delivery_time_mins"].median())
df["order_value"] = df["order_value"].fillna(df["order_value"].median())
df["rating"] = df["rating"].fillna(round(df["rating"].mean(), 1))
df["category"] = df["category"].fillna(df["category"].mode()[0])

print("\nNull count AFTER filling:")
print(df.isna().sum())

shape_before = df.shape
df = df.drop_duplicates().reset_index(drop=True)
shape_after = df.shape
print(f"\nShape before deduplication: {shape_before}")
print(f"Shape after deduplication:  {shape_after}")

q1 = df["order_value"].quantile(0.25)
q3 = df["order_value"].quantile(0.75)
iqr = q3 - q1
lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

outliers = df[(df["order_value"] < lower_fence) | (df["order_value"] > upper_fence)]
print(f"\nIQR Bounds -> Lower: {lower_fence:.2f}, Upper: {upper_fence:.2f}")
print("Outlier rows detected:")
print(outliers[["order_id", "restaurant_name", "order_value"]])

df["order_value"] = df["order_value"].clip(upper=upper_fence)
print(f"\nMax order_value after clipping at upper fence: {df['order_value'].max():.2f}")
