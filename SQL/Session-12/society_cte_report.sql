USE society_db;

WITH
-- Total yearly units per flat along with its tower
flat_totals AS (
    SELECT
        f.flat_id,
        f.tower,
        SUM(m.units_kwh) AS total_units
    FROM flats f
    JOIN meter_readings m ON f.flat_id = m.flat_id
    GROUP BY f.flat_id, f.tower
),
-- Total yearly units per tower
tower_totals AS (
    SELECT
        tower,
        SUM(total_units) AS tower_units
    FROM flat_totals
    GROUP BY tower
)
SELECT
    ft.flat_id,
    ft.tower,
    ft.total_units,
    ROUND(ft.total_units * 100.0 / tt.tower_units, 1) AS flat_share_pct
FROM flat_totals ft
JOIN tower_totals tt ON ft.tower = tt.tower
ORDER BY flat_share_pct DESC, ft.flat_id ASC
LIMIT 5;