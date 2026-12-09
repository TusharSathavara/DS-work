# Session 10: JOINS - Part 2

This folder contains the SQL queries for **Session 10** using `fest_db` (**Sankalp TechFest 2026**, MySQL dialect).

## Files
- **`fest_joins_part2.sql`** — Self join (`students` referral), 4-table multi-join, duplicate registration detection (`reg_id` `201`–`205`), and simulated `FULL JOIN` via `LEFT JOIN ... UNION ... RIGHT JOIN`.

## Prerequisites
Run **Session 9** (`../Session-9/fest_seed.sql`) first so `fest_db` has 60 students, 8 events, and 200 registrations.

## Key Results
- **Task 1 (`SELF JOIN`):** `25` rows (matches the `25` non-NULL `referred_by` rows).
- **Task 2 (Multi-Join with Referrer):** `200` rows across all registrations (`LEFT JOIN` preserves students without a referrer).
- **Task 3 (Duplicate Detection):** Inserts `reg_id` `201`–`205` and finds `5` duplicate `(student_id, event_id)` pairs with count `2`.
- **Task 4 (`UNION` Full Join):** `215` rows (`205` registrations + `10` unregistered students).

## How to Run
```bash
mysql -u root -p < fest_joins_part2.sql
