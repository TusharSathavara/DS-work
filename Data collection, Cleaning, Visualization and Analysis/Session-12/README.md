# Session 12 – Data Visualization with Seaborn (Part 1)

## Topics Covered
- Introduction to Seaborn using the `penguins` dataset
- Distribution plots (`sns.histplot()` with `kde=True`, avoiding the removed `distplot()` API)
- Axes-level (`sns.kdeplot()`) vs figure-level (`sns.displot()`) APIs
- Categorical plots (`sns.countplot()`, `sns.boxplot()`, `sns.violinplot()`)
- Seaborn styling and themes (`darkgrid` and `whitegrid`) via `sns.set_theme()`

## Assignment Tasks
1. **Penguins distribution plot** – Load `penguins` via `sns.load_dataset('penguins')`, drop missing rows (leaving 333 rows), plot `body_mass_g` with `sns.histplot(hue='species', bins=25, kde=True)`, and save `penguin_hist.png`.
2. **Axes-level vs figure-level APIs** – Compare filled `sns.kdeplot()` on a single Matplotlib `Axes` (`flipper_axes_level.png`) with `sns.displot(kind='kde', hue='species', fill=True, col='island')` (`flipper_figure_level.png`), and print the Python return type of each call.
3. **Categorical plots** – Build a 1×3 subplot grid (`figsize=(15, 4)`) with `countplot` (`island`, `hue='species'`), `boxplot` (`body_mass_g` by `species`), and `violinplot` (`bill_length_mm` by `sex`), each with its own axis and title, saved as `penguin_categorical.png`.
4. **Seaborn themes** – Wrap the 1×3 panel in `make_panel(style, filename)` calling `sns.set_theme(style=style)` before drawing, generate `penguin_darkgrid.png` and `penguin_whitegrid.png`, and verify both files exist.

## Files
- `penguin_seaborn.ipynb` – complete assignment notebook
- `penguin_hist.png` – `body_mass_g` histogram with KDE by species
- `flipper_axes_level.png` – axes-level filled KDE plot of `flipper_length_mm`
- `flipper_figure_level.png` – figure-level faceted KDE plot of `flipper_length_mm` by island
- `penguin_categorical.png` – 1×3 categorical panel (countplot, boxplot, violinplot)
- `penguin_darkgrid.png` – 1×3 categorical panel rendered with `darkgrid` theme
- `penguin_whitegrid.png` – 1×3 categorical panel rendered with `whitegrid` theme

## Final Verification
- Dataset cleaned via `dropna()` retains 333 rows (from 344 raw rows)
- `distplot()` is not used anywhere in the notebook
- Notebook runs cleanly top-to-bottom and saves all six non-empty PNG chart files
