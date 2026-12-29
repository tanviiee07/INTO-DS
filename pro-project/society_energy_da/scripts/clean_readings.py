import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

base = Path(__file__).resolve().parent.parent

input_file = base / "data/raw/society_meter_readings.csv"
output_file = base / "data/processed/readings_monthly.csv"

monthly = defaultdict(list)

with open(input_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        date = datetime.strptime(row["date"], "%d/%m/%Y")
        month = date.strftime("%Y-%m")

        key = (row["flat_id"], month)
        monthly[key].append(float(row["units_kwh"]))

assert len(monthly) == 30, "Expected exactly 30 rows!"

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "flat_id",
        "month",
        "total_kwh",
        "avg_daily_kwh"
    ])

    for (flat, month), values in sorted(monthly.items()):
        total = round(sum(values), 2)
        average = round(sum(values) / len(values), 2)

        writer.writerow([
            flat,
            month,
            f"{total:.2f}",
            f"{average:.2f}"
        ])

print("Successfully created 30 monthly records!")