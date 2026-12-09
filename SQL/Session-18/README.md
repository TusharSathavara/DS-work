# Session 18: Interview Questions + Final Revision

This folder contains the seed generator, database seed script, and SQL interview + optimization queries for **Session 18** using `gym_db` (MySQL dialect).

## Files
- **`make_gym_seed.py`** — Python script (`random.seed(42)`) that generates `gym_seed.sql` with 4 plans, 300 members (`5` shared-email pairs), and 20,000 visits (only members `1`–`260`, inserted in 1,000-row batches).
- **`gym_seed.sql`** — Creates `gym_db` with `plans`, `members`, and `visits` tables and seeds all rows.
- **`gym_interview.sql`** — Solves `LEFT JOIN` inactive members (`40` rows), second-highest fee (`3900`), duplicate emails (`5` rows), `DENSE_RANK()` top-3 members per plan (`13` rows), and `EXPLAIN` before/after `CREATE INDEX idx_visits_member_id`.

## Key Results
- **Never Visited:** `40` rows (`member_id` `261`–`300`).
- **Second-Highest Fee:** `3900` (without `LIMIT` or `OFFSET`).
- **Shared Emails:** `5` rows (`2` members each).
- **Top 3 per Plan (`DENSE_RANK`):** `13` rows.
- **Index Optimization (`member_id = 25`):** `EXPLAIN` drops from full table scan (`ALL`, ~`20000` rows) to `ref` (`idx_visits_member_id`, `83` rows).

## How to Run
```bash
python3 make_gym_seed.py
mysql -u root -p < gym_seed.sql
mysql -u root -p < gym_interview.sql
