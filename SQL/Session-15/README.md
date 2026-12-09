# Session 15: SQL + Python Integration

This folder contains the Jupyter notebook, SQLite database, and daily CSV reports for **Session 15**.

## Files
- **`sql_python_upi.ipynb`** — Builds `upi_payments.db`, tests parameterised `get_payments()` queries, verifies `pandas.groupby()` vs SQL `GROUP BY` with `np.allclose`, and exports daily CSV reports.
- **`upi_payments.db`** — SQLite database containing `2,000` synthetic UPI payment rows in `payments` (`random.seed(42)`).
- **`upi_report_2026-02-05.csv`**, **`upi_report_2026-02-14.csv`**, **`upi_report_2026-02-28.csv`** — Daily category summaries (`transactions`, `total_success_amount_inr`, `flagged_count`).

## Key Results
- **Parameterised Queries:** `('Fuel', 5000)` -> `287` rows, `('Groceries', 10000)` -> `225` rows, `('Bills', 20000)` -> `93` rows.
- **Pandas vs SQL Verification:** `np.allclose` confirmed exact match on both `total_amount` and `txn_count` across all 5 categories.

## How to Run
Open `sql_python_upi.ipynb` and run **Restart & Run All**.
