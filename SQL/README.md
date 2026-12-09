# SQL Module — Assignments, Projects & Assessment

This repository folder contains all 18 hands-on sessions and the **M4-A1 Assessment** for the **SQL** module, covering database design, querying, joins, subqueries, CTEs, window functions, Python + SQLite integration, data visualization, and end-to-end analytics projects (MySQL & SQLite).

## Sessions Overview

| Session | Topic | Key Files |
| :--- | :--- | :--- |
| [Session-1](./Session-1) | Database Introduction & SQL Basics | `coaching_tables.ipynb`, `students.csv`, `batches.csv`, `exam_marks.csv`, `batch_report.csv` |
| [Session-2](./Session-2) | Database Setup + `CREATE TABLE` | `kirana_setup.sql` |
| [Session-3](./Session-3) | `INSERT`, `UPDATE` & `DELETE` | `kirana_data.sql` |
| [Session-4](./Session-4) | `SELECT` Statement Basics | `kirana_select.sql` |
| [Session-5](./Session-5) | `WHERE` Clause + `LIKE` | `make_tiffin_seed.py`, `tiffin_seed.sql`, `tiffin_where.sql` |
| [Session-6](./Session-6) | `ORDER BY` + Sorting | `tiffin_sorting.sql` |
| [Session-7](./Session-7) | Aggregate Functions | `tiffin_aggregates.sql` |
| [Session-8](./Session-8) | `GROUP BY` + `HAVING` | `tiffin_groups.sql` |
| [Session-9](./Session-9) | `JOINS` — Part 1 | `make_fest_seed.py`, `fest_seed.sql`, `fest_joins_part1.sql` |
| [Session-10](./Session-10) | `JOINS` — Part 2 | `fest_joins_part2.sql` |
| [Session-11](./Session-11) | Subqueries | `make_society_seed.py`, `society_seed.sql`, `society_subqueries.sql` |
| [Session-12](./Session-12) | CTE (`WITH` Clause) | `society_cte.sql`, `society_cte_report.sql` |
| [Session-13](./Session-13) | Window Functions — Part 1 | `make_auto_seed.py`, `auto_seed.sql`, `auto_windows_part1.sql` |
| [Session-14](./Session-14) | Window Functions — Part 2 | `auto_windows_part2.sql` |
| [Session-15](./Session-15) | SQL + Python Integration | `sql_python_upi.ipynb`, `upi_payments.db`, `upi_report_*.csv` |
| [Session-16](./Session-16) | SQL Project — Sales Analysis | `recharge_project.ipynb`, `recharge.db`, `plans.csv`, `customers.csv`, `sales.csv`, reports |
| [Session-17](./Session-17) | SQL Project — HR Analysis | `make_hr_seed.py`, `hr_seed.sql`, `hr_insights.sql` |
| [Session-18](./Session-18) | Interview Questions + Final Revision | `make_gym_seed.py`, `gym_seed.sql`, `gym_interview.sql` |

## Assessment (`M4-A1`)

| Section | Focus | Key Files |
| :--- | :--- | :--- |
| [Section A](./Assessment/Section%20A) | Concept Application | `Section_A_Concept_Application.md`, `section_a_q1_pandas.py`–`q6.sql`, `section_a_eda_plots.png` |
| [Section B](./Assessment/Section%20B) | Practical Coding Tasks | `task1_numpy_analysis.py`–`task4_sql_performance.py`, `food_delivery.db`, `food_delivery_dashboard.png`, `restaurant_performance_report.csv` |
| [Section C](./Assessment/Section%20C) | Mini Capstone Project | `food_delivery_app.py`, `food_delivery.db`, `section_c_charts.png`, `food_delivery_report.xlsx` |
| [Section D](./Assessment/Section%20D) | AI-Augmented Learning | `setup_section_d_db.py`, `orders.db`, `step1_ai_original.py`, `step2_corrected_solution.py`, `top3_restaurants_rating.png`, `Section_D_AIAugmented_Learning.md` |

## Tech Stack
- **Databases:** MySQL (`Session-2` to `Session-14`, `Session-17`, `Session-18`), SQLite (`Session-15`, `Session-16`, `Assessment`)
- **Python Libraries:** `pandas`, `numpy`, `sqlite3`, `matplotlib`, `seaborn`, `openpyxl`, `tabulate`
