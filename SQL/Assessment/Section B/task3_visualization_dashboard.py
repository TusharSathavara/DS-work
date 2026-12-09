import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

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

n = 120
chosen_rest = np.random.choice(restaurants, size=n)
df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "customer_name": [f"Customer_{i:03d}" for i in range(1, n + 1)],
    "restaurant_name": chosen_rest,
    "category": [categories[r] for r in chosen_rest],
    "delivery_time_mins": np.random.randint(18, 62, size=n).astype(float),
    "order_value": np.random.randint(160, 720, size=n).astype(float),
    "rating": np.round(np.random.uniform(3.0, 5.0, size=n), 1),
})

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1 (top-left): order count per category
sns.countplot(data=df, x="category", order=df["category"].value_counts().index, ax=axes[0, 0])
axes[0, 0].set_title("Order Count per Category")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Number of Orders")
axes[0, 0].tick_params(axis="x", rotation=20)

# Plot 2 (top-right): delivery_time_mins distribution by category
sns.boxplot(data=df, x="category", y="delivery_time_mins", ax=axes[0, 1])
axes[0, 1].set_title("Delivery Time Distribution by Category")
axes[0, 1].set_xlabel("Category")
axes[0, 1].set_ylabel("Delivery Time (mins)")
axes[0, 1].tick_params(axis="x", rotation=20)

# Plot 3 (bottom-left): horizontal bar chart of average order_value per restaurant
avg_val = df.groupby("restaurant_name")["order_value"].mean().sort_values()
axes[1, 0].barh(avg_val.index, avg_val.values, color="steelblue")
axes[1, 0].set_title("Average Order Value per Restaurant")
axes[1, 0].set_xlabel("Average Order Value (INR)")
axes[1, 0].set_ylabel("Restaurant")

# Plot 4 (bottom-right): correlation heatmap of numeric columns
numeric_cols = df.select_dtypes(include=[np.number])
sns.heatmap(numeric_cols.corr(), annot=True, cmap="coolwarm", fmt=".2f", ax=axes[1, 1])
axes[1, 1].set_title("Correlation Matrix of Numeric Columns")
axes[1, 1].set_xlabel("Features")
axes[1, 1].set_ylabel("Features")

plt.tight_layout()
plt.savefig("food_delivery_dashboard.png", dpi=150, bbox_inches="tight")
print("Saved food_delivery_dashboard.png successfully.")
