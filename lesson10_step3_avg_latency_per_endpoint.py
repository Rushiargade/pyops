# Goal: compute average latency per endpoint path.

log_path = "data/sample_logs/app.log"

f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

count_by_path = {}         # "/api/products" -> how many
total_latency_by_path = {} # "/api/products" -> sum of latencies

for line in lines:
    parts = line.strip().split()
    path = parts[-3]             # third from the end: e.g., "/api/products"
    last_piece = parts[-1]       # e.g., "210ms"

    if last_piece.endswith("ms"):
        latency_value = int(last_piece[:-2])

        # Increase count
        if path in count_by_path:
            count_by_path[path] = count_by_path[path] + 1
        else:
            count_by_path[path] = 1

        # Add to total
        if path in total_latency_by_path:
            total_latency_by_path[path] = total_latency_by_path[path] + latency_value
        else:
            total_latency_by_path[path] = latency_value

# Compute averages into a new dictionary
avg_latency_by_path = {}   # "/api/products" -> average latency
for path in count_by_path:
    total = total_latency_by_path[path]
    count = count_by_path[path]
    avg = total / count
    avg_latency_by_path[path] = avg

print("Average latency by endpoint:", avg_latency_by_path)