# Project: combine logs + simulated checks -> alert rules -> write an alerts report.

# ---------- 1) Read log and compute metrics you already know ----------
log_path = "data/sample_logs/app.log"
latency_warn_ms = 200

# Safe open (basic friendly handling)
lines = None
try:
    f = open(log_path, "r", encoding="utf-8")
    lines = f.readlines()
    f.close()
except FileNotFoundError:
    print("ERROR: log file not found:", log_path)

# Guard: if no lines, skip the rest
if lines is None:
    print("Hint: ensure the sample log exists at", log_path)
else:
    # Compute error_count, total, success_count, slow_count
    total = 0
    success = 0
    error_count = 0
    slow_count = 0

    for i in range(len(lines)):
        text = lines[i].strip()
        if text == "":
            continue

        parts = text.split()
        # Status is the second last piece, latency is the last "NNNms", path is third last
        status_code = int(parts[-2])
        last_piece = parts[-1]

        total = total + 1
        if status_code >= 200 and status_code < 400:
            success = success + 1
        else:
            error_count = error_count + 1

        if last_piece.endswith("ms"):
            latency_value = int(last_piece[:-2])
            if latency_value >= latency_warn_ms:
                slow_count = slow_count + 1

    # Derived values
    if total > 0:
        error_rate_percent = (error_count / total) * 100
    else:
        error_rate_percent = 0.0

    # ---------- 2) Simulated checks from Lesson 11 (kept minimal here) ----------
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

    # Count failed checks
    check_failures = 0
    for i in range(len(http_results)):
        if not http_results[i]["ok"]:
            check_failures = check_failures + 1
    for i in range(len(port_results)):
        if not port_results[i]["ok"]:
            check_failures = check_failures + 1

    # ---------- 3) Alert rules as small functions ----------
    def error_rate_ok(actual_percent, limit_percent):
        return actual_percent < limit_percent

    def slow_ok(slow_count_val, slow_limit):
        return slow_count_val <= slow_limit

    def checks_ok(failed, fail_limit):
        return failed <= fail_limit

    def final_label(is_error_ok, is_slow_ok, is_checks_ok):
        if is_error_ok and is_slow_ok and is_checks_ok:
            return "OK"
        elif (not is_error_ok) and (not is_slow_ok) and (not is_checks_ok):
            return "ALERT"
        else:
            return "WARN"

    # Choose thresholds for this project report
    error_rate_limit_percent = 1.0
    slow_limit = 0
    check_fail_limit = 0

    # Evaluate the rules
    r_ok = error_rate_ok(error_rate_percent, error_rate_limit_percent)
    s_ok = slow_ok(slow_count, slow_limit)
    c_ok = checks_ok(check_failures, check_fail_limit)
    label = final_label(r_ok, s_ok, c_ok)

    # Collect human-readable reasons
    reasons = []
    if not r_ok:
        reasons.append("Error rate " + str(error_rate_percent) + "% >= limit " + str(error_rate_limit_percent) + "%")
    if not s_ok:
        reasons.append("Slow requests " + str(slow_count) + " > limit " + str(slow_limit))
    if not c_ok:
        reasons.append("Health-check failures " + str(check_failures) + " > limit " + str(check_fail_limit))

    # ---------- 4) Write alerts report ----------
    report_path = "reports/alerts_summary.txt"
    lines_out = []
    lines_out.append("PyOps Alerts Summary")
    lines_out.append("Log file: " + log_path)
    lines_out.append("Totals: " + "lines=" + str(total) + " | errors=" + str(error_count) + " | slow=" + str(slow_count))
    lines_out.append("Error rate (%): " + str(error_rate_percent))
    lines_out.append("Health-check failures: " + str(check_failures))
    lines_out.append("Thresholds: error<" + str(error_rate_limit_percent) + "%, slow<=" + str(slow_limit) + ", checks<=" + str(check_fail_limit))
    lines_out.append("FINAL LABEL: " + label)
    lines_out.append("Reasons:")
    if len(reasons) == 0:
        lines_out.append("  None. All signals within limits.")
    else:
        for i in range(len(reasons)):
            lines_out.append("  - " + reasons[i])

    try:
        rf = open(report_path, "w", encoding="utf-8")
        for i in range(len(lines_out)):
            rf.write(lines_out[i] + "\n")
        rf.close()
        print("Alerts report written to", report_path)
    except FileNotFoundError:
        print("Could not write the report. Ensure the 'reports' folder exists.")

    # Also print failing checks to the console for quick visibility
    print("--- Failing checks detail ---")
    for i in range(len(http_results)):
        r = http_results[i]
        if not r["ok"]:
            print("HTTP:", r["url"], "| status:", r["status"], "|", r["message"])
    for i in range(len(port_results)):
        r = port_results[i]
        if not r["ok"]:
            print("PORT:", r["host"], r["port"], "|", r["message"])