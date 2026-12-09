# Session 13: Window Functions - Part 1

This folder contains the seed generator, database seed script, and window function queries for **Session 13** using `auto_db` (MySQL dialect).

## Files
- **`make_auto_seed.py`** — Python script (`random.seed(42)`) that generates `auto_seed.sql` with 30 drivers (`Driver_01`–`Driver_30` across Ahmedabad, Surat, Vadodara, Rajkot) and 900 trips.
- **`auto_seed.sql`** — Creates `auto_db` with `drivers` and `trips` tables and seeds all rows.
- **`auto_windows_part1.sql`** — Runs `AVG() OVER ()`, `ROW_NUMBER()` / `RANK()` / `DENSE_RANK()`, and a two-CTE `PARTITION BY city` top-3 drivers query (`12` rows).

## Key Results
- **Task 2 (`AVG() OVER ()`):** Overall average fare is `214.96` (`diff_from_avg = 165.04` for max-fare `380` trips).
- **Task 3 (Ranking Comparison):** `ROW_NUMBER` increments `1, 2, 3...`, while `RANK` and `DENSE_RANK` tie at `1` on `25 km` trips.
- **Task 4 (Top 3 per City):** Returns `12` rows (`3` drivers × `4` cities).

## How to Run
```bash
python3 make_auto_seed.py
mysql -u root -p < auto_seed.sql
mysql -u root -p < auto_windows_part1.sql
