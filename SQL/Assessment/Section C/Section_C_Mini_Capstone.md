# Section C — Mini Capstone Project (M4-A1)

## Files Included
- `food_delivery_app.py` — Menu-driven console application (`1` Load & Clean Data, `2` Run SQL Analysis, `3` View Charts, `4` Export Report, `0` Exit).
- `food_delivery.db` — SQLite database populated from the cleaned dataset (`restaurants` & `orders`).
- `section_c_charts.png` — Side-by-side Seaborn `countplot` (orders by category) and `barplot` (average delivery time by city).
- `food_delivery_report.xlsx` — Multi-sheet Excel workbook (`Cleaned_Orders`, `Category_Summary`, `Restaurant_Performance`) created with `pandas.ExcelWriter`.

## Verified Console Outputs
- **Option 1 (Cleaning):** Shape `(63, 7)` -> `(60, 7)`, Nulls `9` -> `0`, `2` outliers clipped at `INR 954.50`.
- **Option 2 (SQL Analysis):** `Category_Summary` (`6` categories, led by `North Indian` at `9644`) and `Restaurant_Performance` (`8` restaurants, led by `Pizza Corner` at `5644`).
- **Option 3 (Charts):** Saved `section_c_charts.png`.
- **Option 4 (Export):** Saved `food_delivery_report.xlsx` with 3 sheets.
