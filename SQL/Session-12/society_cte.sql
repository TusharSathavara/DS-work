USE society_db;

-- 27 flats (matches Session 11)
WITH flat_totals AS (
    SELECT
        flat_id,
        SUM(units_kwh) AS total_units,
        SUM(bill_inr) AS total_bill
    FROM meter_readings
    GROUP BY flat_id
)
SELECT
    flat_id,
    total_units,
    total_bill
FROM flat_totals
WHERE total_bill > (SELECT AVG(total_bill) FROM flat_totals)
ORDER BY flat_id;

-- 4 rows, share_pct sums to 100.0
WITH tower_totals AS (
    SELECT
        f.tower,
        SUM(m.units_kwh) AS tower_units
    FROM flats f
    JOIN meter_readings m ON f.flat_id = m.flat_id
    GROUP BY f.tower
),
grand_total AS (
    SELECT SUM(units_kwh) AS total_units
    FROM meter_readings
)
SELECT
    t.tower,
    t.tower_units,
    ROUND(t.tower_units * 100.0 / g.total_units, 1) AS share_pct
FROM tower_totals t
CROSS JOIN grand_total g
ORDER BY t.tower;

-- 12 rows (months 1 to 12)
WITH RECURSIVE months AS (
    SELECT 1 AS m
    UNION ALL
    SELECT m + 1
    FROM months
    WHERE m < 12
)
SELECT
    mo.m AS month_num,
    SUM(r.units_kwh) AS total_units,
    SUM(r.bill_inr) AS total_bill
FROM months mo
LEFT JOIN meter_readings r
    ON EXTRACT(MONTH FROM CONCAT(r.reading_month, '-01')) = mo.m
GROUP BY mo.m
ORDER BY mo.m;