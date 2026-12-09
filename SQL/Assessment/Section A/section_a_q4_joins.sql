-- Section A, Question 4: LEFT JOIN vs INNER JOIN for restaurants with zero orders

SELECT
    r.restaurant_id,
    r.name,
    r.city,
    COALESCE(SUM(o.order_value), 0) AS total_revenue
FROM restaurants r
LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id
GROUP BY r.restaurant_id, r.name, r.city
ORDER BY total_revenue DESC;