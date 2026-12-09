-- Section A, Question 6: CTE (WITH clause) vs Nested Subquery

-- CTE approach (readable, reusable, easy to debug)
WITH top_categories AS (
    SELECT r.category
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    GROUP BY r.category
    ORDER BY COUNT(*) DESC
    LIMIT 5
)
SELECT
    o.order_id,
    r.name AS restaurant_name,
    r.category,
    o.order_value
FROM orders o
JOIN restaurants r ON o.restaurant_id = r.restaurant_id
WHERE r.category IN (SELECT category FROM top_categories);