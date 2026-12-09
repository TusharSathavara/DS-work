USE fest_db;

-- 25 rows (matches non-NULL referred_by count)
SELECT
    s.student_name AS student,
    ref.student_name AS referred_by_name
FROM students s
INNER JOIN students ref ON s.referred_by = ref.student_id;

-- 200 rows
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    ref.student_name AS referred_by_name
FROM registrations r
INNER JOIN students s ON r.student_id = s.student_id
INNER JOIN events e ON r.event_id = e.event_id
LEFT JOIN students ref ON s.referred_by = ref.student_id
ORDER BY r.reg_id;

-- Allow duplicate (student_id, event_id) pairs for Task 3
ALTER TABLE registrations
    ADD INDEX idx_student_id (student_id),
    DROP INDEX uq_student_event;

INSERT INTO registrations (reg_id, student_id, event_id, reg_date)
VALUES
    (201, 27, 6, '2026-02-15'),
    (202, 7, 2, '2026-02-22'),
    (203, 1, 5, '2026-02-07'),
    (204, 40, 1, '2026-02-17'),
    (205, 49, 1, '2026-02-16');

-- 5 rows, each with count 2
SELECT
    s.student_name,
    e.event_name,
    COUNT(*) AS times_registered
FROM registrations r
INNER JOIN students s ON r.student_id = s.student_id
INNER JOIN events e ON r.event_id = e.event_id
GROUP BY r.student_id, r.event_id, s.student_name, e.event_name
HAVING COUNT(*) > 1;

-- 215 rows (205 registrations + 10 students with none)
SELECT
    s.student_id,
    s.student_name,
    r.reg_id,
    r.event_id
FROM students s
LEFT JOIN registrations r ON s.student_id = r.student_id
UNION
SELECT
    s.student_id,
    s.student_name,
    r.reg_id,
    r.event_id
FROM students s
RIGHT JOIN registrations r ON s.student_id = r.student_id;