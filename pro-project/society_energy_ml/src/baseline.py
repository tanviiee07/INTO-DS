import csv
import pickle
from pathlib import Path

base = Path(__file__).resolve().parent.parent

data_file = base / "data/readings_monthly.csv"

readings = {}

with open(data_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        flat = row["flat_id"]
        month = row["month"]
        avg = float(row["avg_daily_kwh"])

        readings.setdefault(flat, {})[month] = avg

errors = []
predictions = {}

for flat, months in readings.items():
    jan = months["2026-01"]
    feb = months["2026-02"]
    march = months["2026-03"]

    prediction = (jan + feb) / 2
    predictions[flat] = prediction

    errors.append(abs(march - prediction))

mae = sum(errors) / len(errors)

(base / "saved_artifacts").mkdir(exist_ok=True)
(base / "models").mkdir(exist_ok=True)

with open(base / "saved_artifacts/baseline_mae.txt", "w") as file:
    file.write(f"{mae:.2f}")

with open(base / "models/baseline_model.pkl", "wb") as file:
    pickle.dump(predictions, file)

print("Baseline model created!")
print(f"MAE: {mae:.2f}")   