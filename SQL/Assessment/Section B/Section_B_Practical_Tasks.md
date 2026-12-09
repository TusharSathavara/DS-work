# Section B — Practical Coding Tasks (M4-A1)

## Files Included
- `task1_numpy_analysis.py` — 30-day NumPy order & revenue analysis, boolean peak-day mask, and `5×6` weekly reshape.
- `task2_data_cleaning.py` — Pandas cleaning pipeline (median/mean/mode imputation, deduplication, IQR outlier clipping).
- `task3_visualization_dashboard.py` & `food_delivery_dashboard.png` — 2×2 Matplotlib/Seaborn dashboard (`countplot`, `boxplot`, `barh`, `heatmap`).
- `task4_sql_performance.py`, `task4_queries.sql`, `food_delivery.db`, & `restaurant_performance_report.csv` — SQLite restaurant performance ranking report (`10` restaurants, `40` orders).

## Key Verified Outputs
- **Task 1:** Total orders = `12279`, Total revenue = `INR 743,362.92`, Mean = `409.30`, Std = `195.90`, Highest revenue day index = `10`, Peak days (`> mean + 1 std`) = `4` (`INR 127,639.11`).
- **Task 2:** Nulls reduced from `6` to `0`; shape deduplicated from `(28, 7)` to `(25, 7)`; `2` outliers (`2450.0`, `3100.0`) clipped to upper fence `851.00`.
- **Task 3:** Saved `food_delivery_dashboard.png` (`150` dpi).
- **Task 4:** Top 3 restaurants by revenue: `Kathiyawadi Kitchen` (`3817.80`), `Biryani House` (`3573.71`), `Burger Barn` (`2894.34`).
