-- ============================================================
-- Session 6: ORDER BY + Sorting
-- Dialect: MySQL
-- Database: tiffin_db (Amdavad Dabba Express)
-- File: tiffin_sorting.sql
-- Prerequisite: Run Session 5 (tiffin_seed.sql) first
-- ============================================================

USE tiffin_db;


-- ============================================================
-- Task 1: Basic single-column sorting
-- ============================================================

-- 1a. Sorted by price_inr ascending
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY price_inr ASC;

-- 1b. Sorted by price_inr descending
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY price_inr DESC;

-- 1c. Sorted by order_date descending
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY order_date DESC;


-- ============================================================
-- Task 2: Dispatch-list multi-column ORDER BY (single query)
-- ============================================================

SELECT area, meal_type, delivery_minutes, order_id
FROM tiffin_orders
ORDER BY area ASC, meal_type ASC, delivery_minutes DESC;


-- ============================================================
-- Task 3: Top-record queries using ORDER BY with LIMIT
-- ============================================================

-- 3a. 10 most expensive orders
-- Lowest price_inr in top 10: 246 | Highest price_inr in top 10: 250
SELECT order_id, customer_name, area, meal_type, price_inr
FROM tiffin_orders
ORDER BY price_inr DESC
LIMIT 10;

-- 3b. 5 fastest deliveries among orders rated 5
-- Lowest delivery_minutes: 15 | Highest delivery_minutes: 18
SELECT order_id, customer_name, area, delivery_minutes, rating
FROM tiffin_orders
WHERE rating = 5
ORDER BY delivery_minutes ASC
LIMIT 5;

-- 3c. 5 most recent orders
-- Lowest (oldest) order_date in top 5: 2026-03-30 | Highest (newest) order_date: 2026-03-31
SELECT order_id, customer_name, area, order_date, price_inr
FROM tiffin_orders
ORDER BY order_date DESC
LIMIT 5;


-- ============================================================
-- Task 4: Deterministic leaderboard (top 10 highest-priced orders)
-- ============================================================

-- Run 1 & Run 2 return the exact same 10 order_id values in the same order:
-- 91, 120, 213, 281, 172, 269, 83, 84, 27, 177
SELECT
    order_id,
    customer_name,
    area,
    meal_type,
    price_inr AS top_price_inr
FROM tiffin_orders
ORDER BY price_inr DESC, order_id ASC
LIMIT 10;