USE society_db;

-- 291 rows
SELECT
    reading_id,
    flat_id,
    reading_month,
    units_kwh,
    bill_inr
FROM meter_readings
WHERE units_kwh > (
    SELECT AVG(units_kwh)
    FROM meter_readings
);

-- 27 flats
SELECT
    flat_id,
    tower,
    bhk
FROM flats
WHERE flat_id IN (
    SELECT flat_id
    FROM meter_readings
    GROUP BY flat_id
    HAVING SUM(bill_inr) > (
        SELECT SUM(bill_inr) / COUNT(DISTINCT flat_id)
        FROM meter_readings
    )
);

-- Sum of the 50 total_units values: 171998
SELECT
    f.flat_id,
    f.tower,
    (
        SELECT SUM(m.units_kwh)
        FROM meter_readings m
        WHERE m.flat_id = f.flat_id
    ) AS total_units
FROM flats f
ORDER BY f.flat_id;

-- Total units across all readings: 171998
SELECT SUM(units_kwh) AS overall_total_units
FROM meter_readings;