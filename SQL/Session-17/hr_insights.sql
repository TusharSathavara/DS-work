USE nbfc_hr;

-- Department salary summary (5 rows, headcount 24 each)
SELECT
    d.dept_name,
    COUNT(*) AS headcount,
    ROUND(AVG(e.monthly_salary_inr), 0) AS avg_salary_inr,
    MIN(e.monthly_salary_inr) AS min_salary_inr,
    MAX(e.monthly_salary_inr) AS max_salary_inr,
    SUM(e.monthly_salary_inr) AS total_salary_bill_inr
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY total_salary_bill_inr DESC;

-- Top 3 salary ranks per department using DENSE_RANK (15 rows)
WITH ranked_emp AS (
    SELECT
        d.dept_name,
        e.emp_name,
        e.designation,
        e.monthly_salary_inr,
        DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.monthly_salary_inr DESC) AS salary_rank
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
)
SELECT
    dept_name,
    emp_name,
    designation,
    monthly_salary_inr,
    salary_rank
FROM ranked_emp
WHERE salary_rank <= 3
ORDER BY dept_name ASC, salary_rank ASC, emp_name ASC;

-- Insight: 10 employees earn >1.3x their department average with a 2025 rating <= 2, with 5 of them concentrated in Risk & Compliance.
WITH emp_dept_avg AS (
    SELECT
        e.emp_id,
        e.emp_name,
        d.dept_name,
        e.monthly_salary_inr AS salary,
        ROUND(AVG(e.monthly_salary_inr) OVER (PARTITION BY e.dept_id), 0) AS dept_avg
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
)
SELECT
    a.emp_name,
    a.dept_name,
    a.salary,
    a.dept_avg,
    r.rating
FROM emp_dept_avg a
JOIN performance_reviews r ON a.emp_id = r.emp_id
WHERE r.review_year = 2025
  AND r.rating <= 2
  AND a.salary > 1.3 * a.dept_avg
ORDER BY a.dept_name ASC, a.salary DESC;