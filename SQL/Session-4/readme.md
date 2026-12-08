# Session 4: SELECT Statement Basics

This folder contains the SQL script for **Session 4** using the `kirana_db` database (**Annapurna Kirana Store**, MySQL dialect).

## Files
- **`kirana_select.sql`** — Basic `SELECT` queries, `DISTINCT` queries, column aliases with `LIMIT 5`, and a commented `Common Mistakes` section with fixes.

## Prerequisites
Run **Session 2** (`../Session-2/kirana_setup.sql`) and **Session 3** (`../Session-3/kirana_data.sql`) first so `products` contains the 21 active rows.

## Tasks Covered
1. **Task 1 — `DISTINCT` Queries:**
   - Lists unique `category` values (`8` rows) and unique `(category, supplier_id)` pairs (`16` rows) without `GROUP BY` or aggregate functions.
2. **Task 2 — Stock Value (`LIMIT 5`):**
   - Calculates `unit_price * stock_qty AS stock_value_inr` alongside `item` and `price_inr` for the first 5 rows and records the 5 result rows in comments.
3. **Task 3 — Common Mistakes:**
   - Documents 3 broken `SELECT` statements (misspelt column, missing comma, missing `FROM`) with their MySQL errors as comments, each followed by a working fixed query.
4. **Task 4 — Basic `SELECT`:**
   - Retrieves all columns (`21` rows, `7` columns) and a 3-column projection (`21` rows, `3` columns) with counts documented in comments.

## How to Run
```bash
mysql -u root -p < kirana_select.sql
```