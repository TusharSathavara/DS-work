# Session 17: SQL Project - HR Analysis

This folder contains the seed generator, database seed script, and HR analytics queries for **Session 17** using `nbfc_hr` (MySQL dialect).

## Files
- **`make_hr_seed.py`** — Python script (`random.seed(42)`) that generates `hr_seed.sql` with 5 departments, 120 employees (`24` per department), and 240 performance reviews (`2024` and `2025`).
- **`hr_seed.sql`** — Creates `nbfc_hr` with `departments`, `employees`, and `performance_reviews` tables and seeds all rows.
- **`hr_insights.sql`** — Runs a department salary summary (`5` rows), `DENSE_RANK()` top-3 salaries per department (`15` rows), and a pay-vs-performance insight query.

## Key Results
- **Task 2 (Department Summary):** `5` rows (`24` headcount each), led by `Operations` (`1587500` total monthly bill).
- **Task 3 (`DENSE_RANK()` Top 3):** `15` rows across all 5 departments.
- **Task 4 (Insight Query):** `10` employees earn `> 1.3x` their department average with a `2025` rating `<= 2`, with `5` of them in `Risk & Compliance`.

## How to Run
```bash
python3 make_hr_seed.py
mysql -u root -p < hr_seed.sql
mysql -u root -p < hr_insights.sql
