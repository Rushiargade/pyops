# Lesson 13 Project: one-file runner for metrics, checks, alerts, and reports.

# ------------------------ Config (edit here) ------------------------
LOG_PATH = "data/sample_logs/app.log"
LATENCY_WARN_MS = 200

ERROR_RATE_LIMIT_PERCENT = 1.0
SLOW_LIMIT = 0
CHECK_FAIL_LIMIT = 0

METRICS_REPORT_PATH = "reports/metrics_summary_all.txt"
ALERTS_REPORT_PATH  = "reports/alerts_summary_all.txt"
# --------------------------------------------------------------------

# ------------------------ Unit: log metrics -------------------------
def compute_log_metrics(log_path, latency_warn_ms):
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

# ------------------------ Unit: checks (sim) ------------------------
last_seen_status = {
    "https://shop.example.com/health": 200,
    "https://shop.example.com/api/status": 200,
    "https://pay.example.com/health": 503
}
port_open_map = {
    ("db.internal", 5432): True,
    ("cache.internal", 6379): True,
    ("legacy.internal", 3306): False
}

def http_check_sim(url, expected_min=200, expected_max=399):
    result = {"url": url, "ok": False, "status": None, "message": ""}
    if url in last_seen_status:
        status = last_seen_status[url]
        result["status"] = status
        if status >= expected_min and status <= expected_max:
            result["ok"] = True
            result["message"] = "HTTP OK"
        else:
            result["message"] = "HTTP not OK"
    else:
        result["message"] = "URL not found"
    return result

def port_check_sim(host, port):
    result = {"host": host, "port": port, "ok": False, "message": ""}
    key = (host, port)
    if key in port_open_map:
        is_open = port_open_map[key]
        result["ok"] = is_open
        result["message"] = "Port open" if is_open else "Port closed"
    else:
        result["message"] = "Host/port not found"
    return result

def run_checks():
    http_targets = [
        "https://shop.example.com/health",
        "https://shop.example.com/api/status",
        "https://pay.example.com/health"
    ]
    port_targets = [
        ("db.internal", 5432),
        ("cache.internal", 6379),
        ("legacy.internal", 3306)
    ]

    http_results = []
    for i in range(len(http_targets)):
        http_results.append(http_check_sim(http_targets[i]))

    port_results = []
    for i in range(len(port_targets)):
        host, port = port_targets[i]
        port_results.append(port_check_sim(host, port))

    total = len(http_results) + len(port_results)
    failed = 0
    for i in range(len(http_results)):
        if not http_results[i]["ok"]:
            failed = failed + 1
    for i in range(len(port_results)):
        if not port_results[i]["ok"]:
            failed = failed + 1

    return {
        "ok": True,
        "message": "checks complete",
        "total_checks": total,
        "failed_checks": failed,
        "http_results": http_results,
        "port_results": port_results
    }

# ------------------------ Unit: alert rules -------------------------
def error_rate_ok(actual_percent, limit_percent):
    return actual_percent < limit_percent

def slow_ok(slow_count, slow_limit):
    return slow_count <= slow_limit

def checks_ok(failed, fail_limit):
    return failed <= fail_limit

def final_label(is_error_ok, is_slow_ok, is_checks_ok):
    if is_error_ok and is_slow_ok and is_checks_ok:
        return "OK"
    elif (not is_error_ok) and (not is_slow_ok) and (not is_checks_ok):
        return "ALERT"
    else:
        return "WARN"

def evaluate_alerts(error_rate_percent, slow_count, failed_checks,
                    error_rate_limit_percent, slow_limit, check_fail_limit):
    r_ok = error_rate_ok(error_rate_percent, error_rate_limit_percent)
    s_ok = slow_ok(slow_count, slow_limit)
    c_ok = checks_ok(failed_checks, check_fail_limit)

    label = final_label(r_ok, s_ok, c_ok)

    reasons = []
    if not r_ok:
        reasons.append("Error rate " + str(error_rate_percent) + "% >= " + str(error_rate_limit_percent) + "%")
    if not s_ok:
        reasons.append("Slow requests " + str(slow_count) + " > " + str(slow_limit))
    if not c_ok:
        reasons.append("Check failures " + str(failed_checks) + " > " + str(check_fail_limit))

    return {"label": label, "reasons": reasons}

# ------------------------ Unit: write reports -----------------------
def write_metrics_report(path, metrics_dict):
    try:
        f = open(path, "w", encoding="utf-8")
        f.write("PyOps Metrics Summary\n")
        f.write("Total lines: " + str(metrics_dict["total"]) + "\n")
        f.write("Errors: " + str(metrics_dict["errors"]) + "\n")
        f.write("Slow (>= " + str(LATENCY_WARN_MS) + "ms): " + str(metrics_dict["slow_count"]) + "\n")
        f.write("Error rate (%): " + str(metrics_dict["error_rate_percent"]) + "\n")
        f.close()
        print("Metrics report written to", path)
    except FileNotFoundError:
        print("Could not write metrics report. Ensure 'reports' exists.")

def write_alerts_report(path, label, reasons, thresholds_text):
    try:
        f = open(path, "w", encoding="utf-8")
        f.write("PyOps Alerts Summary\n")
        f.write("FINAL LABEL: " + label + "\n")
        f.write("Thresholds: " + thresholds_text + "\n")
        f.write("Reasons:\n")
        if len(reasons) == 0:
            f.write("  None. All signals within limits.\n")
        else:
            for i in range(len(reasons)):
                f.write("  - " + reasons[i] + "\n")
        f.close()
        print("Alerts report written to", path)
    except FileNotFoundError:
        print("Could not write alerts report. Ensure 'reports' exists.")

# ------------------------ Orchestration (main flow) -----------------
print("PyOps Runner: start")

print("Step 1: metrics...")
metrics = compute_log_metrics(LOG_PATH, LATENCY_WARN_MS)
print("  totals:", metrics["total"], "errors:", metrics["errors"], "slow:", metrics["slow_count"],
      "error_rate%:", metrics["error_rate_percent"])

print("Step 2: checks...")
checks = run_checks()
print("  total checks:", checks["total_checks"], "failed:", checks["failed_checks"])

print("Step 3: alerts...")
evaluation = evaluate_alerts(
    metrics["error_rate_percent"],
    metrics["slow_count"],
    checks["failed_checks"],
    ERROR_RATE_LIMIT_PERCENT,
    SLOW_LIMIT,
    CHECK_FAIL_LIMIT
)
print("  label:", evaluation["label"])

print("Step 4: write reports...")
write_metrics_report(METRICS_REPORT_PATH, metrics)
thresholds_text = "error<" + str(ERROR_RATE_LIMIT_PERCENT) + "%, slow<=" + str(SLOW_LIMIT) + ", checks<=" + str(CHECK_FAIL_LIMIT)
write_alerts_report(ALERTS_REPORT_PATH, evaluation["label"], evaluation["reasons"], thresholds_text)

print("PyOps Runner: done")