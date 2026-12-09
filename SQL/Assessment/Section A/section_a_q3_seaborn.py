import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

np.random.seed(42)
n = 300
categories = np.random.choice(["Biryani", "Pizza", "North Indian", "Chinese", "Desserts"], size=n)
delivery_time = np.random.normal(35, 10, size=n).clip(15, 75)
rating = (5.0 - 0.03 * delivery_time + np.random.normal(0, 0.35, size=n)).clip(1.0, 5.0).round(1)
aov_base = {"Biryani": 340, "Pizza": 420, "North Indian": 380, "Chinese": 310, "Desserts": 210}
aov = np.array([aov_base[c] + np.random.normal(0, 60) for c in categories]).clip(100, 750)

df = pd.DataFrame({
    "restaurant_category": categories,
    "delivery_time_mins": delivery_time,
    "customer_rating": rating,
    "average_order_value": aov,
})

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

sns.regplot(data=df, x="delivery_time_mins", y="customer_rating", ax=axes[0],
            scatter_kws={"alpha": 0.6}, line_kws={"color": "red"})
axes[0].set_title("Delivery Time vs. Customer Rating")
axes[0].set_xlabel("Delivery Time (mins)")
axes[0].set_ylabel("Customer Rating")

sns.boxplot(data=df, x="restaurant_category", y="average_order_value", ax=axes[1])
axes[1].set_title("Average Order Value by Category")
axes[1].set_xlabel("Restaurant Category")
axes[1].set_ylabel("Average Order Value (INR)")
axes[1].tick_params(axis="x", rotation=20)

plt.tight_layout()
plt.savefig("section_a_eda_plots.png", dpi=150, bbox_inches="tight")
print("Saved section_a_eda_plots.png")