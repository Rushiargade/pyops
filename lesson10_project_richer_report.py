# Project: richer metrics report for PyOps
# Contents:
# - status distribution (2xx/3xx/4xx/5xx)
# - latency buckets (<100, 100-199, >=200)
# - average latency per endpoint
# - top three endpoints by average latency (manual scan)
# - total lines scanned

log_path = "data/sample_logs/app.log"
report_path = "reports/metrics_summary.txt"

# 1) Read lines with a friendly error if missing
lines = None
try:
    f = open(log_path, "r", encoding="utf-8")
    lines = f.readlines()
    f.close()
except FileNotFoundError:
    print("ERROR: log file not found:", log_path)

if lines is None:
    print("Hint: check the path or create the sample log file.")
else:
    # 2) Prepare collectors
    status_buckets = {}  # "2xx" -> count
    latency_buckets = {"<100": 0, "100-199": 0, ">=200": 0}
    count_by_path = {}
    total_latency_by_path = {}
    total_lines = 0

    # 3) Scan lines once and fill all collectors
    for line in lines:
        total_lines = total_lines + 1
        parts = line.strip().split()

        # Status distribution
        status_code = int(parts[-2])
        if status_code >= 500:
            sb = "5xx"
        elif status_code >= 400:
            sb = "4xx"
        elif status_code >= 300:
            sb = "3xx"
        elif status_code >= 200:
            sb = "2xx"
        else:
            sb = "1xx"
        if sb in status_buckets:
            status_buckets[sb] = status_buckets[sb] + 1
        else:
            status_buckets[sb] = 1

        # Latency buckets
        last_piece = parts[-1]         # like "12ms"
        if last_piece.endswith("ms"):
            latency_value = int(last_piece[:-2])
            if latency_value < 100:
                latency_buckets["<100"] = latency_buckets["<100"] + 1
            elif latency_value < 200:
                latency_buckets["100-199"] = latency_buckets["100-199"] + 1
            else:
                latency_buckets[">=200"] = latency_buckets[">=200"] + 1

        # Averages per endpoint
        path = parts[-3]
        if path in count_by_path:
            count_by_path[path] = count_by_path[path] + 1
            total_latency_by_path[path] = total_latency_by_path[path] + int(last_piece[:-2])
        else:
            count_by_path[path] = 1
            total_latency_by_path[path] = int(last_piece[:-2])

    # 4) Compute avg latency per endpoint
    avg_by_path = {}
    for path in count_by_path:
        avg = total_latency_by_path[path] / count_by_path[path]
        avg_by_path[path] = avg

    # 5) Manual top-three scan over (path, avg) pairs
    pairs = []
    for path in avg_by_path:
        pairs.append((path, avg_by_path[path]))

    top1_path = None; top1_val = -1
    top2_path = None; top2_val = -1
    top3_path = None; top3_val = -1

    for i in range(len(pairs)):
        p, v = pairs[i]
        if v > top1_val:
            top3_path, top3_val = top2_path, top2_val
            top2_path, top2_val = top1_path, top1_val
            top1_path, top1_val = p, v
        elif v > top2_val:
            top3_path, top3_val = top2_path, top2_val
            top2_path, top2_val = p, v
        elif v > top3_val:
            top3_path, top3_val = p, v

    # 6) Write the report
    rf = None
    try:
        rf = open(report_path, "w", encoding="utf-8")
        rf.write("PyOps Metrics Summary\n")
        rf.write("Log file: " + log_path + "\n")
        rf.write("Total lines: " + str(total_lines) + "\n")
        rf.write("Status distribution: " + str(status_buckets) + "\n")
        rf.write("Latency buckets: " + str(latency_buckets) + "\n")
        rf.write("Average latency by endpoint: " + str(avg_by_path) + "\n")
        rf.write("Top slow endpoints by average latency:\n")
        rf.write("  1) " + str(top1_path) + " -> " + str(top1_val) + " ms\n")
        rf.write("  2) " + str(top2_path) + " -> " + str(top2_val) + " ms\n")
        rf.write("  3) " + str(top3_path) + " -> " + str(top3_val) + " ms\n")
    except Exception:
        print("ERROR: could not write the report:", report_path)
    else:
        print("Metrics report written to", report_path)
    finally:
        if rf is not None:
            rf.close()