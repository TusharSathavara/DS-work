import datetime
import os
import random

random.seed(42)

DEPARTMENTS = [
    (1, "Credit & Underwriting"),
    (2, "Collections & Recovery"),
    (3, "Risk & Compliance"),
    (4, "Operations"),
    (5, "Sales & Distribution"),
]

SALARY_BANDS = {
    "Executive": (18000, 35000),
    "Senior Executive": (35000, 60000),
    "Manager": (60000, 100000),
    "Senior Manager": (100000, 150000),
}
DESIGNATIONS = ["Executive", "Senior Executive", "Manager", "Senior Manager"]
DESIGNATION_WEIGHTS = [0.40, 0.30, 0.20, 0.10]

dept_ids = []
for d_id in range(1, 6):
    dept_ids.extend([d_id] * 24)
random.shuffle(dept_ids)

start_join = datetime.date(2020, 1, 1)
emp_rows = []
for emp_id in range(1, 121):
    emp_name = f"Emp_{emp_id:03d}"
    dept_id = dept_ids[emp_id - 1]
    designation = random.choices(DESIGNATIONS, weights=DESIGNATION_WEIGHTS, k=1)[0]
    low, high = SALARY_BANDS[designation]
    salary = random.randrange(low, high + 500, 500)
    join_date = (start_join + datetime.timedelta(days=random.randint(0, 1800))).isoformat()
    emp_rows.append(
        f"    ({emp_id}, '{emp_name}', {dept_id}, '{designation}', {salary}, '{join_date}')"
    )

review_rows = []
review_id = 1
for emp_id in range(1, 121):
    for year in (2024, 2025):
        rating = random.randint(1, 5)
        review_rows.append(f"    ({review_id}, {emp_id}, {year}, {rating})")
        review_id += 1

dept_rows = [f"    ({d_id}, '{d_name}')" for d_id, d_name in DEPARTMENTS]

sql_content = """CREATE DATABASE IF NOT EXISTS nbfc_hr;
USE nbfc_hr;

DROP TABLE IF EXISTS performance_reviews;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL
);

CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(30) NOT NULL,
    dept_id INT NOT NULL,
    designation VARCHAR(30) NOT NULL,
    monthly_salary_inr INT NOT NULL,
    join_date DATE NOT NULL,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

CREATE TABLE performance_reviews (
    review_id INT PRIMARY KEY,
    emp_id INT NOT NULL,
    review_year INT NOT NULL,
    rating INT NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);

INSERT INTO departments (dept_id, dept_name)
VALUES
""" + ",\n".join(dept_rows) + ";\n\n" + """INSERT INTO employees (emp_id, emp_name, dept_id, designation, monthly_salary_inr, join_date)
VALUES
""" + ",\n".join(emp_rows) + ";\n\n" + """INSERT INTO performance_reviews (review_id, emp_id, review_year, rating)
VALUES
""" + ",\n".join(review_rows) + ";\n"

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hr_seed.sql")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(sql_content)