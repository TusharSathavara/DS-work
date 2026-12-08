-- ============================================================
-- Session 7: Aggregate Functions
-- Dialect: MySQL
-- Database: tiffin_db (Amdavad Dabba Express)
-- File: tiffin_aggregates.sql
-- Prerequisite: Run Session 5 (tiffin_seed.sql) first
-- ============================================================

USE tiffin_db;


-- ============================================================
-- Task 3: Set rating = NULL for late deliveries (> 60 min) & count orders
-- ============================================================

-- Ensure rating column allows NULL before updating
ALTER TABLE tiffin_orders
MODIFY COLUMN rating INT NULL;

-- Preview rows that will be updated (49 rows)
SELECT order_id, customer_name, delivery_minutes, rating
FROM tiffin_orders
WHERE order_id > 0 AND delivery_minutes > 60;

-- Update rating to NULL for orders with delivery_minutes above 60
UPDATE tiffin_orders
SET rating = NULL
WHERE order_id > 0 AND delivery_minutes > 60;

-- Result: total_orders = 300, rated_orders = 251
SELECT
    COUNT(*) AS total_orders,
    COUNT(rating) AS rated_orders
FROM tiffin_orders;


-- ============================================================
-- Task 4: Overall KPI query across all orders
-- ============================================================

-- Result row:
-- +-------------+---------------+-------------+-------------+
-- | revenue_inr | avg_price_inr | fastest_min | slowest_min |
-- +-------------+---------------+-------------+-------------+
-- |      144191 |        159.28 |          15 |          70 |
-- +-------------+---------------+-------------+-------------+
SELECT
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(price_inr), 2) AS avg_price_inr,
    MIN(delivery_minutes) AS fastest_min,
    MAX(delivery_minutes) AS slowest_min
FROM tiffin_orders;


-- ============================================================
-- Task 1: NULL handling query (AVG vs COALESCE + unrated count)
-- ============================================================

-- Result: avg_rating = 2.97, avg_rating_null_as_zero = 2.48, unrated_orders = 49
-- Check: unrated_orders (49) = total_orders (300) - rated_orders (251)
SELECT
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(COALESCE(rating, 0)), 2) AS avg_rating_null_as_zero,
    COUNT(*) - COUNT(rating) AS unrated_orders
FROM tiffin_orders;


-- ============================================================
-- Task 2: Business report for Jain meals ordered in February 2026 only
-- (No GROUP BY used)
-- ============================================================

-- Result: jain_feb_orders = 27, jain_feb_revenue_inr = 11550,
--         jain_feb_avg_rating = 2.95, jain_feb_slowest_min = 69
SELECT
    COUNT(*) AS jain_feb_orders,
    SUM(quantity * price_inr) AS jain_feb_revenue_inr,
    ROUND(AVG(rating), 2) AS jain_feb_avg_rating,
    MAX(delivery_minutes) AS jain_feb_slowest_min
FROM tiffin_orders
WHERE meal_type = 'Jain'
  AND order_date BETWEEN '2026-02-01' AND '2026-02-28';