# Session 12: CTE (WITH Clause)

This folder contains the CTE queries and tower-share report for **Session 12** using `society_db` (MySQL dialect).

## Files
- **`society_cte.sql`** — `flat_totals` above-average bill query (`27` flats), `tower_totals` + `grand_total` share breakdown (`4` towers), and `WITH RECURSIVE` monthly totals (`12` months).
- **`society_cte_report.sql`** — Uses `flat_totals` and `tower_totals` CTEs (without window functions) to return the top 5 flats by share of their own tower's units.

## Prerequisites
Run **Session 11** (`../Session-11/society_seed.sql`) first so `society_db` has 50 flats and 600 meter readings.

## Key Results
- **Task 1 (`flat_totals`):** `27` flats above average `total_bill` (matches Session 11).
- **Task 2 (`tower_totals` + `grand_total`):** `4` towers (`A`: `24.7%`, `B`: `30.6%`, `C`: `28.6%`, `D`: `16.1%`, summing to `100.0%`).
- **Task 3 (`WITH RECURSIVE`):** `12` monthly rows (`1`–`12`).
- **Task 4 (`society_cte_report.sql`):** Top 5 flats (`22`, `12`, `15`, `5`, `4`).

## How to Run
```bash
mysql -u root -p < society_cte.sql
mysql -u root -p < society_cte_report.sql
