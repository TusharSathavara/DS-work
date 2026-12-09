# Session 14: Window Functions - Part 2

This folder contains the time-series window function queries for **Session 14** using `auto_db` (MySQL dialect).

## Files
- **`auto_windows_part2.sql`** — Uses a `daily` CTE (`90` days) with `LAG()`, `LEAD()`, cumulative `SUM() OVER (ORDER BY trip_date)`, and a 7-day moving average (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`).

## Prerequisites
Run **Session 13** (`../Session-13/auto_seed.sql`) first so `auto_db` has 900 trips across 90 days.

## Key Results
- **Task 1 (`LAG`):** First 15 days with `prev_day_fare` and `change_inr` (Day 1 shows `NULL`).
- **Task 2 (`LEAD`):** `19` days where `next_day_fare < 0.85 * total_fare_inr`.
- **Task 3 (Running Total):** Final `cumulative_fare_inr` (`193460`) matches `SELECT SUM(fare_inr) FROM trips;` (`193460`).
- **Task 4 (Full Daily Report):** `90` rows including 7-day moving average `ma7_fare_inr`.

## How to Run
```bash
mysql -u root -p < auto_windows_part2.sql
