# Session 8: GROUP BY + HAVING

This folder contains the SQL grouping and post-aggregation filtering queries for **Session 8** using `tiffin_db` (**Amdavad Dabba Express**, MySQL dialect).

## Files
- **`tiffin_groups.sql`** — Per-area summary (`8` rows), `(area, meal_type)` breakdown (`32` rows), adjusted `HAVING` area filter (`4` areas), and `february_area_report` (`3` areas).

## Prerequisites
Run **Session 5** (`../Session-5/tiffin_seed.sql`) and **Session 7** (`../Session-7/tiffin_aggregates.sql`) first so `tiffin_orders` has the 300 rows with `NULL` ratings on late deliveries.

## Key Results
- **Task 1 (Per Area):** `8` rows sorted by `revenue_inr` descending (`Vastrapur` highest at `21890`).
- **Task 2 (`area` + `meal_type`):** `32` rows (`8 areas × 4 meal types`).
- **Task 3 (`HAVING` Thresholds):** Adjusted to `COUNT(*) >= 35 AND AVG(delivery_minutes) > 42.5`, returning **4 areas** (`Vastrapur`, `Satellite`, `Bopal`, `Naroda`).
- **Task 4 (`february_area_report`):** `WHERE` Feb 2026 + `HAVING revenue_inr > 5000`, returning **3 areas** (`Gota`: `6692`, `Navrangpura`: `5929`, `Vastrapur`: `5580`).

## How to Run
```bash
mysql -u root -p < tiffin_groups.sql
