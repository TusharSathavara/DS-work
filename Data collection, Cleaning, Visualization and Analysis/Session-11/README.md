# Session 11 – Data Visualization: Matplotlib (Part 2)

## Topics Covered
- Subplots and 2×2 chart grids
- Styling lines and markers
- Dual-axis charts using `twinx()`
- Plotting categorical data as boxplots
- Chart annotations and text labels

## Files
- `auto_subplots.ipynb` – complete assignment notebook
- `auto_trips.csv` – same 600-trip dataset reused from Session 10
- `trip_grid.png` – 2×2 grid of four visualizations
- `fare_vs_trips_dual.png` – daily fare and trip count on dual axes
- `fare_by_area_box.png` – fare distribution boxplots for five areas
- `fare_peak_annotated.png` – daily fare chart with highest day annotation and average line
- `session11_verification.csv` – validation results

## Dataset
- 600 auto-rickshaw trips
- Date period: 01 April 2025 to 30 April 2025
- Areas: Navrangpura, Maninagar, Satellite, Vastrapur, Paldi
- Dataset reused from Session 10 without regeneration or modification

## Final Verification
- 600 rows and 600 unique trip IDs
- All four PNG chart files exist
- Annotated date equals the `idxmax()` date of daily total fare
