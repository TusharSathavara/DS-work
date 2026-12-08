# Session 6: ORDER BY + Sorting

This folder contains the SQL sorting queries for **Session 6** using `tiffin_db` (**Amdavad Dabba Express**, MySQL dialect).

## Files
- **`tiffin_sorting.sql`** — Single-column `ORDER BY`, multi-column dispatch sorting, `ORDER BY` + `LIMIT` top records, and a deterministic tie-broken leaderboard query.

## Prerequisites
Run **Session 5** (`../Session-5/tiffin_seed.sql`) first so `tiffin_orders` contains the 300 seed rows.

## Tasks Covered
1. **Task 1 — Single-Column Sorting:**
   - Sorts `order_id, customer_name, price_inr` by `price_inr ASC`, `price_inr DESC`, and `order_date DESC`.
2. **Task 2 — Multi-Column Dispatch List:**
   - Single `ORDER BY area ASC, meal_type ASC, delivery_minutes DESC` query showing `area, meal_type, delivery_minutes, order_id`.
3. **Task 3 — Top-Record Queries (`ORDER BY` + `LIMIT`):**
   - Top 10 most expensive orders (`price_inr`: `246` to `250`).
   - Top 5 fastest deliveries rated `5` (`delivery_minutes`: `15` to `18`).
   - Top 5 most recent orders (`order_date`: `2026-03-30` to `2026-03-31`).
4. **Task 4 — Deterministic Leaderboard:**
   - Top 10 highest-priced orders (`top_price_inr`) sorted by `price_inr DESC, order_id ASC` (`order_id`s: `91, 120, 213, 281, 172, 269, 83, 84, 27, 177`).

## How to Run
```bash
mysql -u root -p < tiffin_sorting.sql
