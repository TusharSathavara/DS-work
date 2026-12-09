# Session 11: Subqueries

This folder contains the seed generator, database seed script, and subquery queries for **Session 11** using `society_db` (MySQL dialect).

## Files
- **`make_society_seed.py`** — Python script (`random.seed(42)`) that generates `society_seed.sql` with 50 flats (`tower` A–D, `bhk` 1–3) and 600 monthly meter readings across 2025.
- **`society_seed.sql`** — Creates `society_db` with `flats` and `meter_readings` tables and inserts all rows.
- **`society_subqueries.sql`** — Runs a scalar `WHERE` subquery, a nested `IN` + `HAVING` subquery, and a correlated `SELECT` subquery.

## Key Results
- **Task 2 (`WHERE` Subquery):** Readings above overall average `units_kwh` — returns `291` rows.
- **Task 3 (Nested `IN` + `HAVING`):** Flats with yearly bill above average yearly bill per flat — returns `27` flats.
- **Task 4 (Correlated `SELECT` Subquery):** Sum of the 50 per-flat `total_units` values (`171998`) matches `SUM(units_kwh)` (`171998`).

## How to Run
```bash
python3 make_society_seed.py
mysql -u root -p < society_seed.sql
mysql -u root -p < society_subqueries.sql
