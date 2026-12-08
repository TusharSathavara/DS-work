-- ============================================================
-- Session 8: GROUP BY + HAVING
-- Dialect: MySQL
-- Database: tiffin_db (Amdavad Dabba Express)
-- File: tiffin_groups.sql
-- Prerequisite: Run Session 5 (tiffin_seed.sql) and Session 7 (tiffin_aggregates.sql) first
-- ============================================================

USE tiffin_db;


-- ============================================================
-- Task 1: Per-area summary (8 rows, sorted by revenue_inr DESC)
-- ============================================================

-- Returned: 8 rows
SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(rating), 2) AS avg_rating
FROM tiffin_orders
GROUP BY area
ORDER BY revenue_inr DESC;


-- ============================================================
-- Task 2: Area + meal_type breakdown
-- ============================================================

-- Returned: 32 rows (at most 32)
SELECT
    area,
    meal_type,
    COUNT(*) AS orders,
    SUM(quantity) AS total_quantity,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area, meal_type
ORDER BY area ASC, meal_type ASC;


-- ============================================================
-- Task 3: HAVING filter on area performance (adjusted to return 2 to 5 areas)
-- ============================================================

-- Default thresholds (orders >= 30, avg_delivery_minutes > 40) returned 7 areas.
-- Adjusted thresholds: orders >= 35 AND avg_delivery_minutes > 42.5
-- Returned 4 areas:
--   1. Vastrapur (42 orders, 42.8 avg min)
--   2. Satellite (38 orders, 45.8 avg min)
--   3. Bopal     (38 orders, 42.7 avg min)
--   4. Naroda    (35 orders, 43.8 avg min)
SELECT
    area,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area
HAVING COUNT(*) >= 35
   AND AVG(delivery_minutes) > 42.5
ORDER BY orders DESC;


-- ============================================================
-- Task 4: february_area_report (Feb 2026 only, HAVING revenue_inr > 5000)
-- ============================================================

-- Returned 3 areas: Gota (6692), Navrangpura (5929), Vastrapur (5580)
SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr
FROM tiffin_orders
WHERE order_date BETWEEN '2026-02-01' AND '2026-02-28'
GROUP BY area
HAVING SUM(quantity * price_inr) > 5000
ORDER BY revenue_inr DESC;