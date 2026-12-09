import os
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

try:
    from tabulate import tabulate
except ImportError:
    tabulate = None


DB_PATH = "food_delivery.db"
CHART_PATH = "section_c_charts.png"
EXCEL_PATH = "food_delivery_report.xlsx"


def print_table(df, title):
    print(f"\n--- {title} ---")
    if tabulate is not None:
        print(tabulate(df, headers="keys", tablefmt="psql", showindex=False))
    else:
        print(df.to_string(index=False))


def load_and_clean_data():
    np.random.seed(42)
    restaurants = [
        ("Spice Route", "North Indian", "Ahmedabad"),
        ("Biryani House", "Biryani", "Surat"),
        ("Pizza Corner", "Pizza", "Vadodara"),
        ("Wok Express", "Chinese", "Ahmedabad"),
        ("Burger Barn", "Fast Food", "Rajkot"),
        ("Sweet Treats", "Desserts", "Surat"),
        ("Dosa Plaza", "South Indian", "Ahmedabad"),
        ("Tandoor Junction", "North Indian", "Vadodara"),
    ]
    n = 60
    idx = np.random.randint(0, len(restaurants), size=n)
    df = pd.DataFrame({
        "order_id": np.arange(1, n + 1),
        "restaurant_name": [restaurants[i][0] for i in idx],
        "category": [restaurants[i][1] for i in idx],
        "city": [restaurants[i][2] for i in idx],
        "delivery_time_mins": np.random.randint(18, 60, size=n).astype(float),
        "order_value": np.random.randint(150, 700, size=n).astype(float),
        "rating": np.round(np.random.uniform(3.1, 5.0, size=n), 1),
    })

    # Inject quality issues: missing values, duplicates, and outliers
    df.loc[[2, 14, 29], "delivery_time_mins"] = np.nan
    df.loc[[5, 22], "order_value"] = np.nan
    df.loc[[8, 35], "rating"] = np.nan
    df.loc[[11, 41], "category"] = np.nan
    df.loc[4, "order_value"] = 2600.0
    df.loc[19, "order_value"] = 3200.0
    df = pd.concat([df, df.iloc[[0, 7, 15]]], ignore_index=True)

    before_shape = df.shape
    before_nulls = int(df.isna().sum().sum())

    df["delivery_time_mins"] = df["delivery_time_mins"].fillna(df["delivery_time_mins"].median())
    df["order_value"] = df["order_value"].fillna(df["order_value"].median())
    df["rating"] = df["rating"].fillna(round(df["rating"].mean(), 1))
    df["category"] = df["category"].fillna(df["category"].mode()[0])

    df = df.drop_duplicates().reset_index(drop=True)

    q1 = df["order_value"].quantile(0.25)
    q3 = df["order_value"].quantile(0.75)
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    outlier_count = int((df["order_value"] > upper_fence).sum())
    df["order_value"] = df["order_value"].clip(upper=upper_fence)

    print("\n=== Data Quality Summary ===")
    print(f"Before Cleaning -> Shape: {before_shape}, Total Nulls: {before_nulls}")
    print(f"After Cleaning  -> Shape: {df.shape}, Total Nulls: {int(df.isna().sum().sum())}")
    print(f"Outliers Capped -> {outlier_count} rows clipped at upper fence INR {upper_fence:.2f}")
    return df


def run_sql_analysis(cleaned_df):
    if cleaned_df is None:
        print("Please run Option 1 (Load & Clean Data) first.")
        return None, None

    conn = sqlite3.connect(DB_PATH)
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

    unique_rests = (
        cleaned_df[["restaurant_name", "category", "city"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )
    unique_rests["restaurant_id"] = np.arange(1, len(unique_rests) + 1)
    rest_rows = unique_rests[["restaurant_id", "restaurant_name", "category", "city"]].values.tolist()
    cursor.executemany("INSERT INTO restaurants VALUES (?, ?, ?, ?)", rest_rows)

    rest_id_map = dict(zip(unique_rests["restaurant_name"], unique_rests["restaurant_id"]))
    orders_rows = [
        (
            int(row.order_id),
            int(rest_id_map[row.restaurant_name]),
            float(row.order_value),
            float(row.delivery_time_mins),
            float(row.rating),
        )
        for row in cleaned_df.itertuples(index=False)
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders_rows)
    conn.commit()

    agg_df = pd.read_sql_query("""
    SELECT
        r.category,
        COUNT(o.order_id) AS total_orders,
        ROUND(SUM(o.order_value), 2) AS total_revenue,
        ROUND(AVG(o.delivery_time_mins), 1) AS avg_delivery_mins
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    GROUP BY r.category
    ORDER BY total_revenue DESC
    """, conn)

    join_df = pd.read_sql_query("""
    SELECT
        r.name AS restaurant_name,
        r.city,
        COUNT(o.order_id) AS total_orders,
        ROUND(SUM(o.order_value), 2) AS total_revenue,
        ROUND(AVG(o.rating), 2) AS avg_rating
    FROM restaurants r
    JOIN orders o ON r.restaurant_id = o.restaurant_id
    GROUP BY r.restaurant_id, r.name, r.city
    ORDER BY total_revenue DESC
    """, conn)

    conn.close()
    print_table(agg_df, "Query 1: Category Summary (GROUP BY)")
    print_table(join_df, "Query 2: Restaurant Performance (JOIN)")
    return agg_df, join_df


def view_charts(cleaned_df):
    if cleaned_df is None:
        print("Please run Option 1 (Load & Clean Data) first.")
        return

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    sns.countplot(
        data=cleaned_df,
        x="category",
        order=cleaned_df["category"].value_counts().index,
        ax=axes[0],
    )
    axes[0].set_title("Orders by Category")
    axes[0].set_xlabel("Category")
    axes[0].set_ylabel("Order Count")
    axes[0].tick_params(axis="x", rotation=20)

    sns.barplot(
        data=cleaned_df,
        x="city",
        y="delivery_time_mins",
        errorbar=None,
        ax=axes[1],
    )
    axes[1].set_title("Average Delivery Time by City")
    axes[1].set_xlabel("City")
    axes[1].set_ylabel("Avg Delivery Time (mins)")

    plt.tight_layout()
    plt.savefig(CHART_PATH, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Charts saved to: {os.path.abspath(CHART_PATH)}")


def export_report(cleaned_df, agg_df, join_df):
    if cleaned_df is None or agg_df is None or join_df is None:
        print("Please run Option 1 and Option 2 before exporting.")
        return

    with pd.ExcelWriter(EXCEL_PATH, engine="openpyxl") as writer:
        cleaned_df.to_excel(writer, sheet_name="Cleaned_Orders", index=False)
        agg_df.to_excel(writer, sheet_name="Category_Summary", index=False)
        join_df.to_excel(writer, sheet_name="Restaurant_Performance", index=False)

    print(f"Excel report exported to: {os.path.abspath(EXCEL_PATH)}")


def main():
    cleaned_df = None
    agg_df = None
    join_df = None

    while True:
        print("\n=== Food Delivery Analytics Menu ===")
        print("(1) Load & Clean Data")
        print("(2) Run SQL Analysis")
        print("(3) View Charts")
        print("(4) Export Report")
        print("(0) Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            cleaned_df = load_and_clean_data()
        elif choice == "2":
            agg_df, join_df = run_sql_analysis(cleaned_df)
        elif choice == "3":
            view_charts(cleaned_df)
        elif choice == "4":
            export_report(cleaned_df, agg_df, join_df)
        elif choice == "0":
            print("Exiting Food Delivery Analytics. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()
