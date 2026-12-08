-- ============================================================
-- Session 4: SELECT Statement Basics
-- Dialect: MySQL
-- Database: kirana_db (Annapurna Kirana Store)
-- File: kirana_select.sql
-- Prerequisite: Run Session 2 (kirana_setup.sql) and Session 3 (kirana_data.sql) first
-- ============================================================

USE kirana_db;


-- ============================================================
-- Task 4: Basic SELECT queries on the 21-row products table
-- ============================================================

-- Returned: 21 rows, 7 columns
SELECT * FROM products;

-- Returned: 21 rows, 3 columns
SELECT product_name, category, unit_price FROM products;


-- ============================================================
-- Task 1: Two DISTINCT queries (no GROUP BY or aggregates)
-- ============================================================

-- Returned: 8 rows
SELECT DISTINCT category FROM products;

-- Returned: 16 rows
SELECT DISTINCT category, supplier_id FROM products;


-- ============================================================
-- Task 2: Stock-value query (first 5 rows with LIMIT 5)
-- ============================================================

SELECT
    product_name AS item,
    unit_price AS price_inr,
    unit_price * stock_qty AS stock_value_inr
FROM products
LIMIT 5;

-- 5 result rows returned:
-- +-----------------------------+-----------+-----------------+
-- | item                        | price_inr | stock_value_inr |
-- +-----------------------------+-----------+-----------------+
-- | Fortune Sunflower Oil 1L    |    156.60 |         7830.00 |
-- | Dhara Mustard Oil 1L        |    178.20 |         7128.00 |
-- | Saffola Gold Oil 1L         |    210.60 |        21060.00 |
-- | Groundnut Filter Oil 1L     |    226.80 |         7938.00 |
-- | India Gate Basmati Rice 1kg |    130.00 |        10400.00 |
-- +-----------------------------+-----------+-----------------+


-- ============================================================
-- Task 3: Common Mistakes (broken queries commented with errors + fixes)
-- ============================================================

-- Mistake 1: Misspelt column name ('produt_name' instead of 'product_name')
-- Error: ERROR 1054 (42S22): Unknown column 'produt_name' in 'field list'
-- SELECT produt_name, unit_price FROM products;

-- Fix 1:
SELECT product_name, unit_price FROM products;


-- Mistake 2: Missing comma between two columns ('product_name' and 'category')
-- Error: ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ', unit_price FROM products' at line 1
-- SELECT product_name category, unit_price FROM products;

-- Fix 2:
SELECT product_name, category, unit_price FROM products;


-- Mistake 3: Missing FROM keyword
-- Error: ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'products' at line 1
-- SELECT * products;

-- Fix 3:
SELECT * FROM products;