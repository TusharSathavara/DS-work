USE auto_db;

-- First 15 days with prev_day_fare and change_inr (day 1 is NULL)
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date) AS prev_day_fare,
    total_fare_inr - LAG(total_fare_inr) OVER (ORDER BY trip_date) AS change_inr
FROM daily
ORDER BY trip_date
LIMIT 15;

-- 19 days where next_day_fare is below 85% of total_fare_inr
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
daily_next AS (
    SELECT
        trip_date,
        total_fare_inr,
        LEAD(total_fare_inr) OVER (ORDER BY trip_date) AS next_day_fare
    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    next_day_fare
FROM daily_next
WHERE next_day_fare < 0.85 * total_fare_inr
ORDER BY trip_date;

-- Running total across 90 days; last cumulative_fare_inr = 193460
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    SUM(total_fare_inr) OVER (ORDER BY trip_date) AS cumulative_fare_inr
FROM daily
ORDER BY trip_date;

-- SELECT SUM(fare_inr) FROM trips = 193460
SELECT SUM(fare_inr) AS total_fare_all
FROM trips;

-- Full 90-day report with LAG, LEAD, running total, and 7-day moving average
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date) AS prev_day_fare,
    LEAD(total_fare_inr) OVER (ORDER BY trip_date) AS next_day_fare,
    SUM(total_fare_inr) OVER (ORDER BY trip_date) AS cumulative_fare_inr,
    ROUND(
        AVG(total_fare_inr) OVER (ORDER BY trip_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW),
        2
    ) AS ma7_fare_inr
FROM daily
ORDER BY trip_date;