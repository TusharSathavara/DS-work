-- ============================================================
-- Session 3: INSERT, UPDATE & DELETE
-- Dialect: MySQL
-- Database: kirana_db (Annapurna Kirana Store)
-- File: kirana_data.sql
-- Prerequisite: Run Session 2 (kirana_setup.sql) first
-- ============================================================

USE kirana_db;


-- ============================================================
-- Task 1: Insert 25 products (1 single-row + 24 multi-row)
-- Categories (8): Oils, Grains, Pulses, Spices, Beverages, Snacks, Dairy, Essentials
-- unit_price: 10 to 400 | stock_qty: 0 to 200 | supplier_id: 1 to 6
-- Exactly 4 products with expiry_date before 2026-01-01
-- ============================================================

INSERT INTO products (product_id, product_name, category, unit_price, stock_qty, expiry_date, supplier_id)
VALUES (1, 'Fortune Sunflower Oil 1L', 'Oils', 145.00, 50, '2026-09-15', 1);

INSERT INTO products (product_id, product_name, category, unit_price, stock_qty, expiry_date, supplier_id)
VALUES
    (2, 'Dhara Mustard Oil 1L', 'Oils', 165.00, 40, '2026-11-20', 1),
    (3, 'Saffola Gold Oil 1L', 'Oils', 195.00, 0, '2026-08-10', 2),
    (4, 'Groundnut Filter Oil 1L', 'Oils', 210.00, 35, '2027-01-15', 2),
    (5, 'India Gate Basmati Rice 1kg', 'Grains', 130.00, 80, '2026-12-01', 3),
    (6, 'Aashirvaad Atta 5kg', 'Grains', 260.00, 60, '2026-07-18', 3),
    (7, 'Kolam Rice 1kg', 'Grains', 75.00, 120, '2026-10-25', 4),
    (8, 'Poha Thick 500g', 'Grains', 42.00, 0, '2026-05-30', 4),
    (9, 'Toor Dal 1kg', 'Pulses', 155.00, 90, '2026-11-12', 5),
    (10, 'Moong Dal Yellow 1kg', 'Pulses', 135.00, 70, '2026-08-22', 5),
    (11, 'Chana Dal 1kg', 'Pulses', 95.00, 110, '2027-02-14', 6),
    (12, 'Masoor Dal 500g', 'Pulses', 68.00, 45, '2025-11-10', 6),
    (13, 'Everest Turmeric Powder 200g', 'Spices', 62.00, 150, '2026-09-30', 1),
    (14, 'MDH Garam Masala 100g', 'Spices', 88.00, 85, '2026-10-14', 2),
    (15, 'Kashmiri Red Chilli Powder 200g', 'Spices', 115.00, 0, '2027-03-01', 3),
    (16, 'Cumin Seeds Jeera 200g', 'Spices', 98.00, 65, '2025-12-20', 4),
    (17, 'Tata Tea Gold 250g', 'Beverages', 148.00, 75, '2026-12-18', 5),
    (18, 'Nescafe Classic Jar 50g', 'Beverages', 175.00, 30, '2027-04-10', 6),
    (19, 'Bournvita Health Drink 500g', 'Beverages', 245.00, 25, '2025-10-05', 1),
    (20, 'Real Mango Juice 1L', 'Beverages', 120.00, 55, '2026-06-15', 2),
    (21, 'Parle-G Gold Biscuits 250g', 'Snacks', 30.00, 200, '2026-07-01', 3),
    (22, 'Haldiram Aloo Bhujia 400g', 'Snacks', 95.00, 95, '2026-08-05', 4),
    (23, 'Amul Butter 500g', 'Dairy', 285.00, 20, '2025-12-28', 5),
    (24, 'Amul Ghee Tin 500ml', 'Dairy', 350.00, 40, '2026-11-30', 6),
    (25, 'Tata Salt Iodized 1kg', 'Essentials', 28.00, 180, '2027-05-01', 4);

SELECT COUNT(*) FROM products;


-- ============================================================
-- Task 2: Insert 6 suppliers (explicit column list)
-- 5 different cities | credit_days: 0 to 45 | last_delivery_date in 2026
-- ============================================================

INSERT INTO suppliers (supplier_id, supplier_name, city, credit_days, last_delivery_date)
VALUES
    (1, 'Patel Agro Traders', 'Surat', 15, '2026-03-10'),
    (2, 'Gujarat Oil Mills', 'Ahmedabad', 30, '2026-04-02'),
    (3, 'Narmada Grain House', 'Vadodara', 20, '2026-02-18'),
    (4, 'Saurashtra Spice Co', 'Rajkot', 45, '2026-05-05'),
    (5, 'Western Consumer Distributors', 'Mumbai', 0, '2026-06-12'),
    (6, 'Tapi Wholesale Mart', 'Surat', 10, '2026-07-01');

SELECT COUNT(*) FROM suppliers;


-- ============================================================
-- Task 3: Diwali preparation UPDATEs (SELECT with same WHERE first)
-- Note: product_id > 0 included so MySQL Safe Update Mode does not block updates
-- ============================================================

-- 3a. Raise unit_price by 8% for Oils category
SELECT * FROM products WHERE product_id > 0 AND category = 'Oils';

UPDATE products
SET unit_price = unit_price * 1.08
WHERE product_id > 0 AND category = 'Oils';

-- 3b. Set stock_qty to 100 for every product whose stock_qty is 0
SELECT * FROM products WHERE product_id > 0 AND stock_qty = 0;

UPDATE products
SET stock_qty = 100
WHERE product_id > 0 AND stock_qty = 0;

-- 3c. Change the city of one supplier
SELECT * FROM suppliers WHERE supplier_id = 3;

UPDATE suppliers
SET city = 'Bharuch'
WHERE supplier_id = 3;


-- ============================================================
-- Task 4: Delete the 4 expired products (expiry_date < '2026-01-01')
-- ============================================================

SELECT * FROM products WHERE product_id > 0 AND expiry_date < '2026-01-01';

DELETE FROM products
WHERE product_id > 0 AND expiry_date < '2026-01-01';

SELECT COUNT(*) FROM products;