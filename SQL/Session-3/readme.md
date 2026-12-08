# Session 3: INSERT, UPDATE & DELETE

This folder contains the SQL script for **Session 3** using the `kirana_db` database (**Annapurna Kirana Store**, MySQL dialect).

## Files
- **`kirana_data.sql`** — Populates `products` and `suppliers`, runs Diwali price/stock/supplier updates, and removes expired inventory.

## Prerequisites
Run **Session 2** (`../Session-2/kirana_setup.sql`) first so the `kirana_db` database and the empty `products` and `suppliers` tables exist.

## Tasks Covered
1. **Task 1 — Insert Products (`25` rows):**
   - Inserts `product_id = 1` with an explicit column list, followed by 24 more products (`product_id` 2–25) in a single multi-row `INSERT`.
   - Covers 8 categories (including `Oils`), `unit_price` between `10` and `400`, `stock_qty` between `0` and `200`, `supplier_id` `1` to `6`, and **4 expired products** (`expiry_date < '2026-01-01'`).
   - Verifies with `SELECT COUNT(*) FROM products;` (`25`).
2. **Task 2 — Insert Suppliers (`6` rows):**
   - Inserts 6 suppliers (`supplier_id` 1–6) across 5 cities with `credit_days` between `0` and `45` and `last_delivery_date` in `2026`, using an explicit column list.
   - Verifies with `SELECT COUNT(*) FROM suppliers;` (`6`).
3. **Task 3 — Diwali `UPDATE` Statements:**
   - Previews affected rows with `SELECT` using the exact same `WHERE` clause before each `UPDATE`:
     - Increases `unit_price` by 8% (`unit_price * 1.08`) for the `Oils` category.
     - Restocks `stock_qty` to `100` where `stock_qty = 0`.
     - Updates `city` for `supplier_id = 3`.
   - Includes `product_id > 0` in product filters so MySQL Safe Update Mode does not block updates.
4. **Task 4 — Delete Expired Products:**
   - Previews the 4 expired rows (`expiry_date < '2026-01-01'`), deletes them, and confirms `SELECT COUNT(*) FROM products;` returns `21`.

## How to Run
```bash
mysql -u root -p < kirana_data.sql
```
