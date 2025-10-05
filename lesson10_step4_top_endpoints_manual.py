# Goal: print the top three endpoints by average latency using only loops and comparisons.

log_path = "data/sample_logs/app.log"

# 1) First, compute avg_latency_by_path (same as Step 3, kept short here)
f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

count_by_path = {}
total_latency_by_path = {}

for line in lines:
    parts = line.strip().split()
    path = parts[-3]
    last_piece = parts[-1]
    if last_piece.endswith("ms"):
        latency_value = int(last_piece[:-2])

        if path in count_by_path:
            count_by_path[path] = count_by_path[path] + 1
            total_latency_by_path[path] = total_latency_by_path[path] + latency_value
        else:
            count_by_path[path] = 1
            total_latency_by_path[path] = latency_value

avg_latency_by_path = {}
for path in count_by_path:
    avg = total_latency_by_path[path] / count_by_path[path]
    avg_latency_by_path[path] = avg

# 2) Build a list of (path, avg) pairs
pairs = []   # will hold tuples like (" /api/cart", 210.0)
for path in avg_latency_by_path:
    pairs.append((path, avg_latency_by_path[path]))

# 3) Find the top three by scanning repeatedly
# Initialize placeholders for the top three
top1_path = None; top1_val = -1
top2_path = None; top2_val = -1
top3_path = None; top3_val = -1

for i in range(len(pairs)):
    p, v = pairs[i]

    # If bigger than top1, push others down
    if v > top1_val:
        top3_path, top3_val = top2_path, top2_val
        top2_path, top2_val = top1_path, top1_val
        top1_path, top1_val = p, v
    # Else if bigger than top2, shift down top2 -> top3
    elif v > top2_val:
        top3_path, top3_val = top2_path, top2_val
        top2_path, top2_val = p, v
    # Else if bigger than top3, place in top3
    elif v > top3_val:
        top3_path, top3_val = p, v

print("Top 1:", top1_path, top1_val)
print("Top 2:", top2_path, top2_val)
print("Top 3:", top3_path, top3_val)