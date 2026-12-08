# Session 2: Database Setup + CREATE TABLE

**Module:** SQL  
**Session:** 2  
**Dialect:** MySQL  
**Fictional Store:** Annapurna Kirana Store  
**SQL Script:** [kirana_setup.sql](./kirana_setup.sql)

---

## Topics Covered

- Choosing and setting up a relational database (`MySQL`)
- Creating and rebuilding a database (`DROP DATABASE IF EXISTS`, `CREATE DATABASE`, `SHOW DATABASES`, `USE`)
- Designing table schemas with `CREATE TABLE`, `PRIMARY KEY`, `NOT NULL`, `VARCHAR`, `DECIMAL(8,2)`, `INT`, and `DATE`
- Diagnosing SQL syntax errors (missing commas and misspelt data types)
- Inspecting database tables and column definitions (`SHOW TABLES`, `DESCRIBE`)

---

## Tasks Covered

1. **Create & Confirm Database (`kirana_db`):**
   - Added `CREATE DATABASE kirana_db;`, `SHOW DATABASES;`, and `USE kirana_db;` in `kirana_setup.sql` for **Annapurna Kirana Store**.

2. **Create `products` Table:**
   - Defined `product_id` (`INT PRIMARY KEY`), `product_name` (`VARCHAR(60) NOT NULL`), `category` (`VARCHAR(30)`), `unit_price` (`DECIMAL(8,2)`), `stock_qty` (`INT`), `expiry_date` (`DATE`), and `supplier_id` (`INT`).

3. **Create `suppliers` Table & Document Failed Attempts:**
   - Included two commented failed attempts above the working `CREATE TABLE suppliers` statement:
     - Missing comma after `supplier_name VARCHAR(60) NOT NULL` (`ERROR 1064 (42000)`)
     - Misspelt data type `VARCHR(40)` (`ERROR 1064 (42000)`)
   - Defined working `suppliers` schema with `supplier_id` (`INT PRIMARY KEY`), `supplier_name` (`VARCHAR(60) NOT NULL`), `city` (`VARCHAR(40)`), `credit_days` (`INT`), and `last_delivery_date` (`DATE`).

4. **Idempotent Rebuild & Verification Commands:**
   - Placed `DROP DATABASE IF EXISTS kirana_db;` followed by `CREATE DATABASE kirana_db;`, `USE kirana_db;`, and both `CREATE TABLE` statements at the top so the script runs cleanly in one go.
   - Ended with `SHOW TABLES;`, `DESCRIBE products;`, and `DESCRIBE suppliers;`.

---

## Note on Execution

Per project workflow, the SQL script was created without executing it against a local database server. When you run `kirana_setup.sql` in your local MySQL client (for example, `mysql -u root -p < kirana_setup.sql` or in MySQL Workbench), you can verify the exact `ERROR 1064` line text on your MySQL version if needed.
