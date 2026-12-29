import random

random.seed(42)

# Rows and columns are counted from 0
scan = [[random.randint(0, 120) for col in range(20)] for row in range(20)]

for row in range(20):
    for col in range(20):
        if (row - 7) ** 2 + (col - 12) ** 2 <= 9:
            scan[row][col] = random.randint(200, 255)

for line in scan: 
    print("".join("#" if value > 180 else "." for value in line))

bright = [(r, c) for r in range(20) for c in range(20) if scan[r][c] > 180]
rows = [r for r, _ in bright]
cols = [c for _, c in bright]

report = [
    f"Bright pixel count: {len(bright)}",
    f"Bounding box: rows {min(rows)}-{max(rows)}, columns {min(cols)}-{max(cols)}",
    "FLAG" if len(bright) >= 15 else "NO FLAG",
]

with open("scan_report.txt", "w") as f:
    f.write("\n".join(report) + "\n")

print("\n".join(report))