# Step 2: One function that reads the log and returns metrics.

def compute_log_metrics(log_path, latency_warn_ms):
    # Safe open
    lines = None
    try:
        f = open(log_path, "r", encoding="utf-8")
        lines = f.readlines()
        f.close()
    except FileNotFoundError:
        print("ERROR: log file not found:", log_path)

    if lines is None:
        return {
            "ok": False,
            "message": "No lines read",
            "total": 0,
            "errors": 0,
            "slow_count": 0,
            "error_rate_percent": 0.0
        }

    total = 0
    errors = 0
    slow_count = 0

    for i in range(len(lines)):
        text = lines[i].strip()
        if text == "":
            continue

        parts = text.split()
        status_code = int(parts[-2])
        last_piece = parts[-1]

        total = total + 1
        if status_code >= 200 and status_code < 400:
            # success
            pass
        else:
            errors = errors + 1

        if last_piece.endswith("ms"):
            latency_value = int(last_piece[:-2])
            if latency_value >= latency_warn_ms:
                slow_count = slow_count + 1

    if total > 0:
        error_rate_percent = (errors / total) * 100
    else:
        error_rate_percent = 0.0

    return {
        "ok": True,
        "message": "metrics computed",
        "total": total,
        "errors": errors,
        "slow_count": slow_count,
        "error_rate_percent": error_rate_percent
    }

# Try it quickly
log_path = "data/sample_logs/app.log"
metrics = compute_log_metrics(log_path, 200)
print(metrics)