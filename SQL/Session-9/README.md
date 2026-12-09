# Session 9: JOINS - Part 1

This folder contains the seed generator, database seed script, and `JOIN` queries for **Session 9** using `fest_db` (**Sankalp TechFest 2026**, MySQL dialect).

## Files
- **`make_fest_seed.py`** — Python script (`random.seed(42)`) that generates `fest_seed.sql` with 60 students (`~25` with `referred_by`), 8 events, and 200 unique `(student_id, event_id)` registrations.
- **`fest_seed.sql`** — Creates `fest_db` with `students`, `events`, and `registrations` tables and seeds all rows.
- **`fest_joins_part1.sql`** — Runs `INNER JOIN`, `LEFT JOIN`, and `RIGHT JOIN` queries across the three tables.

## Key Results
- **Task 2 (`INNER JOIN`):** Joins `registrations`, `students`, and `events` — returns `200` rows.
- **Task 3 (`LEFT JOIN`):** Finds students with no registration (`reg_id IS NULL`) — returns `10` rows (`student_id` `51` to `60`).
- **Task 4 (`RIGHT JOIN`):** Finds events with no registrations (`reg_id IS NULL`) — returns `2` rows (`event_id` `7` and `8`).

## How to Run
```bash
python3 make_fest_seed.py
mysql -u root -p < fest_seed.sql
mysql -u root -p < fest_joins_part1.sql
