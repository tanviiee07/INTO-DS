import csv
import random
from collections import Counter

random.seed(42)

patients = []
for i in range(1, 101):
    p = {
        "patient_id": f"P{i:03d}",
        "age": random.randint(20, 80),
        "weight_kg": random.randint(45, 95),
        "systolic_bp": random.randint(100, 180),
        "fasting_sugar": random.randint(70, 200),
    }
    points = (p["systolic_bp"] >= 140) + (p["fasting_sugar"] >= 126) + (p["age"] >= 55)
    p["risk_points"] = points
    p["risk_level"] = "Low" if points == 0 else "Medium" if points == 1 else "High"
    # fictional supplement: 0.4 mg per kg, to the nearest 5 mg
    p["dose_mg"] = 5 * round(0.4 * p["weight_kg"] / 5)
    patients.append(p)

with open("clinic_triage.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=patients[0].keys())
    writer.writeheader()
    writer.writerows(patients)

counts = Counter(p["risk_level"] for p in patients)
for level in ["Low", "Medium", "High"]:
    print(f"{level}: {counts[level]}")