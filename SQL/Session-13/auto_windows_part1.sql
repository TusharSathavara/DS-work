USE auto_db;

-- 20 most expensive trips vs overall average fare
SELECT
    trip_id,
    distance_km,
    fare_inr,
    ROUND(AVG(fare_inr) OVER (), 2) AS avg_fare_all,
    ROUND(fare_inr - AVG(fare_inr) OVER (), 2) AS diff_from_avg
FROM trips
ORDER BY fare_inr DESC, trip_id ASC
LIMIT 20;

-- 15 longest trips comparing ROW_NUMBER, RANK, and DENSE_RANK
SELECT
    trip_id,
    distance_km,
    ROW_NUMBER() OVER (ORDER BY distance_km DESC, trip_id ASC) AS row_num,
    RANK() OVER (ORDER BY distance_km DESC) AS rnk,
    DENSE_RANK() OVER (ORDER BY distance_km DESC) AS dense_rnk
FROM trips
ORDER BY distance_km DESC, trip_id ASC
LIMIT 15;

-- Top 3 highest-earning drivers per city (12 rows)
WITH driver_totals AS (
    SELECT
        d.driver_id,
        d.driver_name,
        d.city,
        SUM(t.fare_inr) AS total_fare
    FROM drivers d
    JOIN trips t ON d.driver_id = t.driver_id
    GROUP BY d.driver_id, d.driver_name, d.city
),
ranked_drivers AS (
    SELECT
        driver_id,
        driver_name,
        city,
        total_fare,
        ROW_NUMBER() OVER (PARTITION BY city ORDER BY total_fare DESC, driver_id ASC) AS city_rank
    FROM driver_totals
)
SELECT
    city,
    city_rank,
    driver_id,
    driver_name,
    total_fare
FROM ranked_drivers
WHERE city_rank <= 3
ORDER BY city ASC, city_rank ASC;