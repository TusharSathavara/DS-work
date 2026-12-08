# Session 7: Aggregate Functions

This folder contains the SQL aggregate queries for **Session 7** using `tiffin_db` (**Amdavad Dabba Express**, MySQL dialect).

## Files
- **`tiffin_aggregates.sql`** — Sets `rating` to `NULL` for late deliveries (`delivery_minutes > 60`), compares `COUNT(*)` vs `COUNT(rating)`, computes store-wide KPIs (`SUM`, `AVG`, `MIN`, `MAX`), demonstrates `COALESCE` NULL handling, and builds a February 2026 Jain-meals business report.

## Prerequisites
Run **Session 5** (`../Session-5/tiffin_seed.sql`) first so `tiffin_orders` contains the 300 seed rows.

## Key Results
- **Task 3 (`COUNT(*)` vs `COUNT(rating)`):** `total_orders = 300`, `rated_orders = 251` (`49` late orders updated to `NULL`).
- **Task 4 (Overall KPIs):** `revenue_inr = 144191`, `avg_price_inr = 159.28`, `fastest_min = 15`, `slowest_min = 70`.
- **Task 1 (`NULL` Handling):** `avg_rating = 2.97`, `avg_rating_null_as_zero = 2.48`, `unrated_orders = 49` (`300 - 251`).
- **Task 2 (Feb 2026 Jain Report):** `jain_feb_orders = 27`, `jain_feb_revenue_inr = 11550`, `jain_feb_avg_rating = 2.95`, `jain_feb_slowest_min = 69`.

## How to Run
```bash
mysql -u root -p < tiffin_aggregates.sql
