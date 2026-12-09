# Session 16: SQL Project - Sales Analysis

This folder contains the end-to-end SQL + Python sales analysis project for **Session 16** (`recharge.db`).

## Files
- **`recharge_project.ipynb`** — Generates seed CSVs, loads them into `recharge.db`, and runs SQL queries to produce dashboard-ready reports.
- **`plans.csv`** (`6` rows), **`customers.csv`** (`150` rows), **`sales.csv`** (`1,500` rows) — Synthetic telecom recharge datasets (`np.random.seed(42)`).
- **`recharge.db`** — SQLite database holding `plans`, `customers`, and `sales`.
- **`monthly_channel_revenue.csv`** — Monthly revenue and recharge counts across `App`, `Retail`, and `Wallet` (`18` rows).
- **`top_customers.csv`** — Top 10 customers by total spend with city.
- **`plan_report.csv`** — Per-plan recharges, revenue, and `share_pct` (`6` rows).
- **`kpi_summary.csv`** — Overall KPIs (`total_revenue_inr = 707980`, `total_recharges = 1500`, `active_customers = 150`, `avg_recharge_inr = 471.99`).

## How to Run
Open `recharge_project.ipynb` and run **Restart & Run All**.
