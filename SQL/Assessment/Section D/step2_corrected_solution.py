import os
import sqlite3
import sys
import matplotlib.pyplot as plt
import pandas as pd

DB_PATH = "orders.db"
CHART_PATH = "top3_restaurants_rating.png"


def main():
    if not os.path.exists(DB_PATH):
        print(f"Error: Database file '{DB_PATH}' does not exist.")
        sys.exit(1)

    conn = sqlite3.connect(DB_PATH)
    query = """
    SELECT
        restaurant_name,
        ROUND(AVG(rating), 2) AS avg_rating,
        ROUND(SUM(order_value), 2) AS total_revenue,
        COUNT(*) AS order_count
    FROM food_delivery_orders
    GROUP BY restaurant_name
    HAVING COUNT(*) >= 5
    ORDER BY avg_rating DESC, total_revenue DESC
    LIMIT 3;
    """

    try:
        df = pd.read_sql_query(query, conn)
    finally:
        conn.close()

    if df.empty:
        print("No restaurants found with at least 5 orders.")
        return

    total_top3_rev = df["total_revenue"].sum()
    if total_top3_rev == 0:
        df["revenue_share_pct"] = 0.0
    else:
        df["revenue_share_pct"] = ((df["total_revenue"] / total_top3_rev) * 100.0).round(2)

    print("Top 3 Restaurants by Average Rating (>= 5 orders):")
    print(df.to_string(index=False))

    df_plot = df.sort_values("avg_rating", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.barh(df_plot["restaurant_name"], df_plot["avg_rating"], color="#2b7bba")

    for bar, share in zip(bars, df_plot["revenue_share_pct"]):
        width = bar.get_width()
        ax.text(
            width + 0.05,
            bar.get_y() + bar.get_height() / 2,
            f"Rev Share: {share:.1f}%",
            va="center",
            fontsize=9,
        )

    ax.set_xlim(0, 5.6)
    ax.set_title("Top 3 Restaurants by Average Rating (Min. 5 Orders)")
    ax.set_xlabel("Average Customer Rating")
    ax.set_ylabel("Restaurant Name")

    plt.tight_layout()
    plt.savefig(CHART_PATH, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved chart to {CHART_PATH}")


if __name__ == "__main__":
    main()
