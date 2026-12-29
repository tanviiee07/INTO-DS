import csv
import datetime
import json
import math
import statistics

with open("kirana_sales.csv", newline="") as f:
    milk = [
        (datetime.datetime.strptime(r["date"], "%d/%m/%Y").date(), int(r["units_sold"]))
        for r in csv.DictReader(f)
        if r["item"] == "milk_packet"
    ]

milk.sort()
train, test = milk[:56], milk[56:]

# Order for each weekday (0 = Monday): mean + 1 sample std dev, rounded up
weekday_orders = {}
for wd in range(7):
    units = [u for d, u in train if d.weekday() == wd]
    weekday_orders[wd] = math.ceil(statistics.mean(units) + statistics.stdev(units))

# Packets are whole units, so the mean is rounded up
fixed_order = math.ceil(statistics.mean(u for _, u in train))


def evaluate(order_for):
    """Unsold milk is not carried over to the next day."""
    stockout_days = sum(u > order_for(d) for d, u in test)
    leftover_units = sum(max(order_for(d) - u, 0) for d, u in test)
    return {"stockout_days": stockout_days, "leftover_units": leftover_units}


names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
result = {
    "weekday_policy": {
        "orders": {names[wd]: q for wd, q in weekday_orders.items()},
        **evaluate(lambda d: weekday_orders[d.weekday()]),
    },
    "fixed_policy": {
        "daily_order": fixed_order,
        **evaluate(lambda d: fixed_order),
    },
}

with open("policy_comparison.json", "w") as f:
    json.dump(result, f, indent=2)

print(json.dumps(result, indent=2))