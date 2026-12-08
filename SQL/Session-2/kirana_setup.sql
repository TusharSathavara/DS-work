-- ============================================================
-- Session 2: Database Setup + CREATE TABLE
-- Dialect: MySQL
-- Fictional Store: Annapurna Kirana Store
-- File: kirana_setup.sql
-- ============================================================

-- Task 1 & Task 4: Rebuild kirana_db from scratch and verify it exists
DROP DATABASE IF EXISTS kirana_db;
CREATE DATABASE kirana_db;

SHOW DATABASES;

USE kirana_db;


-- ============================================================
-- Task 2: Create the products table
-- ============================================================
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(60) NOT NULL,
    category VARCHAR(30),
    unit_price DECIMAL(8,2),
    stock_qty INT,
    expiry_date DATE,
    supplier_id INT
);


-- ============================================================
-- Task 3: Create the suppliers table
-- Failed attempts kept as commented lines with error messages
-- ============================================================

-- Failed Attempt 1: Missing comma after supplier_name VARCHAR(60) NOT NULL
-- Error: ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'city VARCHAR(40), credit_days INT, last_delivery_date DATE)' at line 4
-- CREATE TABLE suppliers (
--     supplier_id INT PRIMARY KEY,
--     supplier_name VARCHAR(60) NOT NULL
--     city VARCHAR(40),
--     credit_days INT,
--     last_delivery_date DATE
-- );

-- Failed Attempt 2: Misspelt data type VARCHR(40) for city
-- Error: ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'VARCHR(40), credit_days INT, last_delivery_date DATE)' at line 4
-- CREATE TABLE suppliers (
--     supplier_id INT PRIMARY KEY,
--     supplier_name VARCHAR(60) NOT NULL,
--     city VARCHR(40),
--     credit_days INT,
--     last_delivery_date DATE
-- );

-- Working version of suppliers table
CREATE TABLE suppliers (
    supplier_id INT PRIMARY KEY,
    supplier_name VARCHAR(60) NOT NULL,
    city VARCHAR(40),
    credit_days INT,
    last_delivery_date DATE
);


-- ============================================================
-- Task 4: List tables and show structure of products
-- ============================================================
SHOW TABLES;
DESCRIBE products;
DESCRIBE suppliers;
