import csv
import json
from itertools import combinations

BASE = ["age", "monthly_fee_inr", "visits_last_30"]

with open("gym_balanced.csv", newline="") as f:
    rows = list(csv.DictReader(f))
train = [r for r in rows if r["split"] == "train"]
test = [r for r in rows if r["split"] == "test"]


def features(row):
    """3 original features, plus ratio and product of every pair = 9."""
    out = {name: float(row[name]) for name in BASE}
    for a, b in combinations(BASE, 2):
        out[f"{a} / ({b} + 1)"] = float(row[a]) / (float(row[b]) + 1)
        out[f"{a} * {b}"] = float(row[a]) * float(row[b])
    return out


def predict(value, threshold, direction):
    return int(value < threshold if direction == "below" else value > threshold)


def f1_score(predicted, actual):
    tp = sum(p == 1 and a == 1 for p, a in zip(predicted, actual))
    fp = sum(p == 1 and a == 0 for p, a in zip(predicted, actual))
    fn = sum(p == 0 and a == 1 for p, a in zip(predicted, actual))
    return 2 * tp / (2 * tp + fp + fn) if tp else 0.0


train_x = [features(r) for r in train]
train_y = [int(r["churned"]) for r in train]
test_x = [features(r) for r in test]
test_y = [int(r["churned"]) for r in test]

best = None
for name in train_x[0]:
    values = [x[name] for x in train_x]
    low, high = min(values), max(values)
    for i in range(25):
        threshold = low + i * (high - low) / 24
        for direction in ("below", "above"):
            score = f1_score([predict(v, threshold, direction) for v in values], train_y)
            if best is None or score > best["train_f1"]:
                best = {"feature": name, "direction": direction,
                        "threshold": threshold, "train_f1": score}

test_f1 = f1_score(
    [predict(x[best["feature"]], best["threshold"], best["direction"]) for x in test_x],
    test_y)

with open("gym_baseline_report.json") as f:
    midpoint = json.load(f)["threshold"]
midpoint_f1 = f1_score(
    [predict(x["visits_last_30"], midpoint, "below") for x in test_x], test_y)

best["threshold"] = round(best["threshold"], 3)
best["train_f1"] = round(best["train_f1"], 3)
best["test_f1"] = round(test_f1, 3)
best["midpoint_rule_test_f1"] = round(midpoint_f1, 3)

with open("best_rule.json", "w") as f:
    json.dump(best, f, indent=2)

print(json.dumps(best, indent=2))