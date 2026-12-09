import datetime
import os
import random

random.seed(42)

CITIES = (
    ["Ahmedabad"] * 8
    + ["Surat"] * 8
    + ["Vadodara"] * 7
    + ["Rajkot"] * 7
)

driver_rows = []
for driver_id in range(1, 31):
    driver_name = f"Driver_{driver_id:02d}"
    city = CITIES[driver_id - 1]
    driver_rows.append(f"    ({driver_id}, '{driver_name}', '{city}')")

start_date = datetime.date(2026, 1, 1)
trip_rows = []
for trip_id in range(1, 901):
    driver_id = random.randint(1, 30)
    trip_date = (start_date + datetime.timedelta(days=(trip_id - 1) % 90)).isoformat()
    distance_km = random.randint(1, 25)
    fare_inr = 30 + 14 * distance_km
    trip_rows.append(
        f"    ({trip_id}, {driver_id}, '{trip_date}', {distance_km}, {fare_inr})"
    )

sql_content = """CREATE DATABASE IF NOT EXISTS auto_db;
USE auto_db;

DROP TABLE IF EXISTS trips;
DROP TABLE IF EXISTS drivers;

CREATE TABLE drivers (
    driver_id INT PRIMARY KEY,
    driver_name VARCHAR(30) NOT NULL,
    city VARCHAR(30) NOT NULL
);

CREATE TABLE trips (
    trip_id INT PRIMARY KEY,
    driver_id INT NOT NULL,
    trip_date DATE NOT NULL,
    distance_km INT NOT NULL,
    fare_inr INT NOT NULL,
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id)
);

INSERT INTO drivers (driver_id, driver_name, city)
VALUES
""" + ",\n".join(driver_rows) + ";\n\n" + """INSERT INTO trips (trip_id, driver_id, trip_date, distance_km, fare_inr)
VALUES
""" + ",\n".join(trip_rows) + ";\n"

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auto_seed.sql")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(sql_content)