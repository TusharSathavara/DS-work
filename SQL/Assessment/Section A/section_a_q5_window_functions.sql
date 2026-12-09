-- Section A, Question 5: Rank delivery agents per city and compare with agent ranked above

SELECT
    agent_id,
    agent_name,
    city,
    completed_deliveries,
    DENSE_RANK() OVER (
        PARTITION BY city
        ORDER BY completed_deliveries DESC
    ) AS city_rank,
    LAG(completed_deliveries) OVER (
        PARTITION BY city
        ORDER BY completed_deliveries DESC
    ) AS prev_agent_deliveries
FROM agent_monthly_stats
ORDER BY city ASC, city_rank ASC;