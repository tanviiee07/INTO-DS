import csv
import datetime
import random

random.seed(42)

# item: (typical weekday units, price in rupees)
ITEMS = {
    "milk_packet": (40, 30),
    "bread": (20, 45),
    "eggs_tray": (10, 210),
}

with open("kirana_sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "item", "units_sold", "price_inr"])
    for i in range(84):
        day = datetime.date(2026, 1, 1) + datetime.timedelta(days=i)
        boost = 1.3 if day.weekday() >= 5 else 1.0  # 5 = Saturday, 6 = Sunday
        for item, (base, price) in ITEMS.items():
            units = round(base * boost * random.uniform(0.9, 1.1))
            writer.writerow([day.strftime("%d/%m/%Y"), item, units, price])

print("Saved kirana_sales.csv with", 84 * len(ITEMS), "rows")