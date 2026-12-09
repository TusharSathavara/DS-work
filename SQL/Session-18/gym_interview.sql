USE gym_db;

-- 40 rows (members 261 to 300)
SELECT
    m.member_id,
    m.member_name,
    m.email
FROM members m
LEFT JOIN visits v ON m.member_id = v.member_id
WHERE v.visit_id IS NULL
ORDER BY m.member_id;

-- 1 row (3900)
SELECT MAX(fee_inr) AS second_highest_fee
FROM plans
WHERE fee_inr < (SELECT MAX(fee_inr) FROM plans);

-- 5 rows
SELECT
    email,
    COUNT(*) AS member_count
FROM members
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY email;

-- 13 rows (top 3 visit_count ranks per plan)
WITH visit_counts AS (
    SELECT
        m.member_id,
        m.member_name,
        m.plan_id,
        COUNT(v.visit_id) AS visit_count
    FROM members m
    JOIN visits v ON m.member_id = v.member_id
    GROUP BY m.member_id, m.member_name, m.plan_id
),
ranked_members AS (
    SELECT
        plan_id,
        member_id,
        member_name,
        visit_count,
        DENSE_RANK() OVER (PARTITION BY plan_id ORDER BY visit_count DESC) AS rnk
    FROM visit_counts
)
SELECT
    plan_id,
    member_id,
    member_name,
    visit_count,
    rnk
FROM ranked_members
WHERE rnk <= 3
ORDER BY plan_id ASC, rnk ASC, member_id ASC;

ANALYZE TABLE visits;

-- Before index: type = ALL (full table scan), rows ~ 20000, Extra = Using where
EXPLAIN
SELECT visit_id, visit_date
FROM visits
WHERE member_id = 25;

CREATE INDEX idx_visits_member_id ON visits (member_id);

ANALYZE TABLE visits;

-- After index: type = ref, key = idx_visits_member_id, rows = 83
EXPLAIN
SELECT visit_id, visit_date
FROM visits
WHERE member_id = 25;