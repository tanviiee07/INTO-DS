"""Problem: predict which members will not renew."""
import csv
import json
import random
import statistics

random.seed(42)

FEES = {"Monthly": 999, "Quarterly": 899, "Annual": 699}

# 1. Collect: create the two raw files
members, visits = [], []
for i in range(1, 301):
    member_id = f"G{i:03d}"
    age = random.randint(18, 60)
    plan = random.choice(list(FEES))
    churned = 1 if random.random() < 0.15 else 0
    members.append({"member_id": member_id, "age": age, "plan": plan,
                    "monthly_fee_inr": FEES[plan], "churned": churned})
    count = random.randint(0, 8) if churned else random.randint(4, 26)
    visits.append({"member_id": member_id, "visits_last_30": count})

with open("members.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=members[0].keys())
    writer.writeheader()
    writer.writerows(members)

with open("visits.json", "w") as f:
    json.dump(visits, f, indent=2)

# 2. Merge by member_id
with open("members.csv", newline="") as f:
    rows = list(csv.DictReader(f))
with open("visits.json") as f:
    visit_map = {v["member_id"]: v["visits_last_30"] for v in json.load(f)}
for row in rows:
    row["visits_last_30"] = visit_map[row["member_id"]]

# 3. Make the data dirty on purpose
for row in random.sample(rows, 15):
    row["age"] = ""
rows += [dict(row) for row in random.sample(rows, 10)]
print("Dirty rows:", len(rows))

# 4. Repair: remove repeated members, then fill blank ages with the median
unique = {}
for row in rows:
    unique.setdefault(row["member_id"], row)
clean = list(unique.values())

median_age = round(statistics.median(int(r["age"]) for r in clean if r["age"] != ""))
blanks = 0
for row in clean:
    if row["age"] == "":
        row["age"] = median_age
        blanks += 1

with open("gym_clean.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=clean[0].keys())
    writer.writeheader()
    writer.writerows(clean)

print(f"Filled {blanks} blank ages with {median_age}")
print("Clean rows:", len(clean))