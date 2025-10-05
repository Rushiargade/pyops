# Goal: group each line into a latency bucket, then count the buckets.

log_path = "data/sample_logs/app.log"
latency_warn_ms = 200

f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

buckets = {
    "<100": 0,
    "100-199": 0,
    ">=200": 0
}

for line in lines:
    parts = line.strip().split()
    last_piece = parts[-1]          # like "12ms" or "210ms"

    if last_piece.endswith("ms"):
        latency_value = int(last_piece[:-2])
        if latency_value < 100:
            buckets["<100"] = buckets["<100"] + 1
        elif latency_value < 200:
            buckets["100-199"] = buckets["100-199"] + 1
        else:
            buckets[">=200"] = buckets[">=200"] + 1

print("Latency buckets:", buckets)