import csv
import random
import statistics

random.seed(42)

with open("gym_clean.csv", newline="") as f:
    rows = list(csv.DictReader(f))

for i, row in enumerate(rows):
    row["split"] = "train" if i < 210 else "test"
    row["is_synthetic"] = 0

train = rows[:210]
churned = [r for r in train if r["churned"] == "1"]
needed = (len(train) - len(churned)) - len(churned)

stats = {}
for col in ("age", "visits_last_30"):
    values = [int(r[col]) for r in churned]
    stats[col] = (statistics.mean(values), statistics.stdev(values))

synthetic = []
for i in range(1, needed + 1):
    age = round(random.gauss(*stats["age"]))
    visits = round(random.gauss(*stats["visits_last_30"]))
    source = random.choice(churned)
    synthetic.append({
        "member_id": f"S{i:03d}",
        "age": min(max(age, 18), 60),
        "plan": source["plan"],
        "monthly_fee_inr": source["monthly_fee_inr"],
        "churned": "1",
        "visits_last_30": min(max(visits, 0), 30),
        "split": "train",
        "is_synthetic": 1,
    })

with open("gym_balanced.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(train + synthetic + rows[210:])

print(f"Real churned in train: {len(churned)}")
print(f"Synthetic added: {len(synthetic)}")
print(f"Train: {len(train) + len(synthetic)} rows, test: {len(rows) - 210} rows")