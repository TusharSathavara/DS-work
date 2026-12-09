import os
import random

random.seed(42)

TOWERS = ["A", "B", "C", "D"]
MONTHS = [f"2025-{m:02d}" for m in range(1, 13)]

flat_rows = []
flat_bhk = {}
for flat_id in range(1, 51):
    tower = random.choice(TOWERS)
    bhk = random.randint(1, 3)
    flat_bhk[flat_id] = bhk
    flat_rows.append(f"    ({flat_id}, '{tower}', {bhk})")

reading_rows = []
reading_id = 1
for flat_id in range(1, 51):
    bhk = flat_bhk[flat_id]
    if bhk == 1:
        low, high = 40, 220
    elif bhk == 2:
        low, high = 180, 420
    else:
        low, high = 320, 600

    for month in MONTHS:
        units_kwh = random.randint(low, high)
        bill_inr = round(units_kwh * 7.5, 2)
        reading_rows.append(
            f"    ({reading_id}, {flat_id}, '{month}', {units_kwh}, {bill_inr:.2f})"
        )
        reading_id += 1

sql_content = """CREATE DATABASE IF NOT EXISTS society_db;
USE society_db;

DROP TABLE IF EXISTS meter_readings;
DROP TABLE IF EXISTS flats;

CREATE TABLE flats (
    flat_id INT PRIMARY KEY,
    tower CHAR(1) NOT NULL,
    bhk INT NOT NULL
);

CREATE TABLE meter_readings (
    reading_id INT PRIMARY KEY,
    flat_id INT NOT NULL,
    reading_month CHAR(7) NOT NULL,
    units_kwh INT NOT NULL,
    bill_inr DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (flat_id) REFERENCES flats(flat_id)
);

INSERT INTO flats (flat_id, tower, bhk)
VALUES
""" + ",\n".join(flat_rows) + ";\n\n" + """INSERT INTO meter_readings (reading_id, flat_id, reading_month, units_kwh, bill_inr)
VALUES
""" + ",\n".join(reading_rows) + ";\n"

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "society_seed.sql")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(sql_content)