import datetime
import os
import random

random.seed(42)

PLANS = [
    (1, "Monthly Basic", 800),
    (2, "Quarterly Fit", 2100),
    (3, "Half-Yearly Pro", 3900),
    (4, "Annual Elite", 7000),
]

shared_map = {
    2: "shared_01@lohafit.in", 102: "shared_01@lohafit.in",
    3: "shared_02@lohafit.in", 103: "shared_02@lohafit.in",
    4: "shared_03@lohafit.in", 104: "shared_03@lohafit.in",
    5: "shared_04@lohafit.in", 105: "shared_04@lohafit.in",
    6: "shared_05@lohafit.in", 106: "shared_05@lohafit.in",
}

join_start = datetime.date(2025, 1, 1)
member_rows = []
for member_id in range(1, 301):
    member_name = f"Member_{member_id:03d}"
    plan_id = random.randint(1, 4)
    email = shared_map.get(member_id, f"member_{member_id:03d}@lohafit.in")
    joined_on = (join_start + datetime.timedelta(days=random.randint(0, 364))).isoformat()
    member_rows.append(
        f"    ({member_id}, '{member_name}', {plan_id}, '{email}', '{joined_on}')"
    )

visit_start = datetime.date(2026, 1, 1)
visit_batches = []
current_batch = []
for visit_id in range(1, 20001):
    member_id = random.randint(1, 260)
    visit_date = (visit_start + datetime.timedelta(days=random.randint(0, 180))).isoformat()
    current_batch.append(f"    ({visit_id}, {member_id}, '{visit_date}')")
    if len(current_batch) == 1000:
        visit_batches.append(
            "INSERT INTO visits (visit_id, member_id, visit_date)\nVALUES\n"
            + ",\n".join(current_batch)
            + ";"
        )
        current_batch = []

plan_rows = [f"    ({pid}, '{pname}', {fee})" for pid, pname, fee in PLANS]

sql_content = """CREATE DATABASE IF NOT EXISTS gym_db;
USE gym_db;

DROP TABLE IF EXISTS visits;
DROP TABLE IF EXISTS members;
DROP TABLE IF EXISTS plans;

CREATE TABLE plans (
    plan_id INT PRIMARY KEY,
    plan_name VARCHAR(40) NOT NULL,
    fee_inr INT NOT NULL
);

CREATE TABLE members (
    member_id INT PRIMARY KEY,
    member_name VARCHAR(40) NOT NULL,
    plan_id INT NOT NULL,
    email VARCHAR(60) NOT NULL,
    joined_on DATE NOT NULL,
    FOREIGN KEY (plan_id) REFERENCES plans(plan_id)
);

CREATE TABLE visits (
    visit_id INT PRIMARY KEY,
    member_id INT NOT NULL,
    visit_date DATE NOT NULL
);

INSERT INTO plans (plan_id, plan_name, fee_inr)
VALUES
""" + ",\n".join(plan_rows) + ";\n\n" + """INSERT INTO members (member_id, member_name, plan_id, email, joined_on)
VALUES
""" + ",\n".join(member_rows) + ";\n\n" + "\n\n".join(visit_batches) + "\n"

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gym_seed.sql")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(sql_content)