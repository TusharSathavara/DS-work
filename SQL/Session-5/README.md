# Session 5: WHERE Clause + LIKE

This folder contains the seed generator, database seed script, and `WHERE` / `LIKE` query script for **Session 5** using `tiffin_db` (**Amdavad Dabba Express**, MySQL dialect).

## Files
- **`make_tiffin_seed.py`** — Python script (`random.seed(42)`) that generates `tiffin_seed.sql` with 300 synthetic Ahmedabad tiffin orders.
- **`tiffin_seed.sql`** — Creates `tiffin_db`, the `tiffin_orders` table, and inserts 300 rows across 8 Ahmedabad areas, 4 meal types (`Veg`, `Jain`, `Diet`, `Regular`), and Jan–Mar 2026 dates.
- **`tiffin_where.sql`** — Runs 8 filtering queries (`WHERE`, `AND`/`OR`, `<>`, `BETWEEN`, `IN`, and `LIKE`) with exact row counts recorded in comments.

## Query Row Counts (`300` total rows)
- **Task 3 (`WHERE`, `OR` brackets, `<>`):**
  - `delivery_minutes > 45`: `118` rows
  - `meal_type = 'Jain' AND price_inr <= 100`: `10` rows
  - `(area = 'Bopal' OR area = 'Satellite') AND meal_type <> 'Veg'`: `55` rows
- **Task 4 (`BETWEEN` & `IN`):**
  - `order_date BETWEEN '2026-02-01' AND '2026-02-14' AND price_inr BETWEEN 100 AND 180`: `17` rows
  - `area IN ('Bopal', 'Gota', 'Naroda') AND meal_type IN ('Jain', 'Diet')`: `61` rows
- **Task 1 (`LIKE` with `%` wildcard):**
  - `customer_name LIKE 'M%'`: `64` rows
  - `customer_name LIKE '%Shah'`: `43` rows
  - `customer_name LIKE 'M%Shah'`: `13` rows

## How to Run
```bash
python3 make_tiffin_seed.py
mysql -u root -p < tiffin_seed.sql
mysql -u root -p < tiffin_where.sql
