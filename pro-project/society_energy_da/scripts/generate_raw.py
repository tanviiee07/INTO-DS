import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

output = Path(__file__).resolve().parent.parent / "data/raw/society_meter_readings.csv"
output.parent.mkdir(parents=True, exist_ok=True)

start = date(2026, 1, 1)

with output.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "flat_id", "units_kwh"])

    for day in range(90):
        current_date = start + timedelta(days=day)

        for flat in range(101, 111):
            units = round(random.uniform(2.0, 30.0), 1)

            writer.writerow([
                current_date.strftime("%d/%m/%Y"),
                f"A{flat}",
                units
            ])

print("900 rows generated successfully!")