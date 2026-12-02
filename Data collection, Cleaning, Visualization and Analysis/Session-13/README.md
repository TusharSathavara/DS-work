# Session 13 – Data Visualization with Seaborn (Part 2)

## Topics Covered
- Multivariate exploration using `sns.pairplot()`
- Correlation analysis with upper-triangle masked `sns.heatmap()`
- Figure-level visualizations: `sns.relplot()`, `sns.catplot()`, and `sns.displot()`
- Regression scatter plots with marginal histograms using `sns.jointplot()`
- Group trends and 95% confidence intervals

## Assignment Tasks
1. **Pairplot** – Load `mpg` via `sns.load_dataset('mpg')`, drop missing rows (leaving 392 rows), plot `mpg`, `horsepower`, `weight`, and `acceleration` with `hue='origin'` and `corner=True`, and save `mpg_pairplot.png`.
2. **Correlation Heatmap** – Compute `corr(numeric_only=True)`, hide the upper triangle using an `np.triu` mask, render `sns.heatmap(annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1)` as `mpg_corr.png`, and print the column most negatively correlated with `mpg`.
3. **Three Figure-level Charts** – Build `sns.relplot(kind='line')` (`mpg` by `model_year`, `hue='origin'`), `sns.catplot(kind='bar')` (mean `mpg` by `cylinders`, `errorbar=('ci', 95)`), and `sns.displot()` (`mpg`, `hue='origin'`, `kde=True`), saving `mpg_relplot.png`, `mpg_catplot.png`, and `mpg_displot.png` via `savefig()`.
4. **Jointplot** – Build `sns.jointplot()` of `weight` vs `mpg` with `kind='reg'`, save as `mpg_joint.png`, and verify six files match `Path('.').glob('mpg_*.png')`.

## Files
- `mpg_seaborn.ipynb` – complete assignment notebook
- `mpg_pairplot.png` – corner pairplot of key numeric features by origin
- `mpg_corr.png` – lower-triangle numeric correlation heatmap
- `mpg_relplot.png` – line plot of MPG across model years by origin
- `mpg_catplot.png` – bar chart of mean MPG by cylinder count with 95% CI
- `mpg_displot.png` – MPG histogram and KDE distribution by origin
- `mpg_joint.png` – weight vs MPG regression jointplot with marginal histograms

## Final Verification
- Dataset cleaned via `dropna()` has shape `(392, 9)` (down from `(398, 9)`)
- Most negatively correlated numeric column with `mpg` is `weight` (`-0.8322`)
- Notebook runs cleanly top-to-bottom and produces all six non-empty `mpg_*.png` files
