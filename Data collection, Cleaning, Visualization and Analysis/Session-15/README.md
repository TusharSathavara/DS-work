# Taxi Trip Analysis – Session 15

## Overview
Auto EDA and case-study setup using Seaborn's `taxis` dataset.

## Assignment tasks
1. Load `sns.load_dataset("taxis")`, sample 3,000 rows with `random_state=42`, and create a YData Profiling report.
2. Compare cash trips against other payment types using Sweetviz, with `fare` as the target.
3. Explore the sample with D-Tale: Correlations view for distance, fare, tip and total; Describe view for tip.
4. Verify the strongest numeric correlation while excluding the diagonal and any pair involving `total`.

## Repository structure
- `notebooks/taxi_autoeda.ipynb`
- `reports/taxi_profile.html`
- `reports/taxi_sweetviz_cash_vs_other.html`
- `reports/dtale_correlations.png`
- `reports/taxi_corr_check.png`
- `data/processed/taxi_sample.csv`

## Libraries
Seaborn, Pandas, NumPy, Matplotlib, ydata-profiling, Sweetviz, D-Tale

## Important
The notebook loads the official Seaborn dataset and regenerates the exact reproducible 3,000-row sample and reports when run in an environment with internet access and the listed packages installed.
The included sample/report previews in this package are illustrative generated artifacts; regenerate them by running the notebook to obtain exact outputs from the official Seaborn dataset.
