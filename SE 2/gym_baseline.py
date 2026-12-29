import csv
import json
import statistics

with open("gym_clean.csv", newline="") as f:
    rows = list(csv.DictReader(f))

actual = [int(r["churned"]) for r in rows]
visits = [int(r["visits_last_30"]) for r in rows]

mean_churned = statistics.mean(v for v, a in zip(visits, actual) if a == 1)
mean_retained = statistics.mean(v for v, a in zip(visits, actual) if a == 0)
threshold = (mean_churned + mean_retained) / 2

tp = fp = fn = tn = 0
for v, a in zip(visits, actual):
    predicted = 1 if v < threshold else 0
    if predicted == 1 and a == 1:
        tp += 1
    elif predicted == 1:
        fp += 1
    elif a == 1:
        fn += 1
    else:
        tn += 1

report = {
    "threshold": round(threshold, 3),
    "accuracy": round((tp + tn) / len(rows), 3),
    "precision": round(tp / (tp + fp), 3) if tp + fp else 0,
    "recall": round(tp / (tp + fn), 3) if tp + fn else 0,
    "always_stays_accuracy": round(actual.count(0) / len(rows), 3),
}

with open("gym_baseline_report.json", "w") as f:
    json.dump(report, f, indent=2)

print(f"TP={tp} FP={fp} FN={fn} TN={tn}")
print(json.dumps(report, indent=2))