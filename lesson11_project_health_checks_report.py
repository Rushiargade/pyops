# Project: run simulated HTTP and port checks and write a text report.

# Simulated data
last_seen_status = {
    "https://shop.example.com/health": 200,
    "https://shop.example.com/api/status": 200,
    "https://pay.example.com/health": 503,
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

# Targets to check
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

# Run checks
http_results = []
port_results = []

for i in range(len(http_targets)):
    http_results.append(http_check_sim(http_targets[i]))

for i in range(len(port_targets)):
    host, port = port_targets[i]
    port_results.append(port_check_sim(host, port))

# Compute label
total_checks = len(http_results) + len(port_results)
failed = 0

for r in http_results:
    if not r["ok"]:
        failed = failed + 1

for r in port_results:
    if not r["ok"]:
        failed = failed + 1

if failed == 0:
    label = "OK"
elif failed == total_checks:
    label = "ALERT"
else:
    label = "WARN"

print("Overall:", label, "| total:", total_checks, "| failed:", failed)

# Prepare lines for a text report
lines = []
lines.append("PyOps Health Checks Report")
lines.append("Overall: " + label)
lines.append("Total checks: " + str(total_checks))
lines.append("Failed checks: " + str(failed))
lines.append("")
lines.append("HTTP checks:")
for r in http_results:
    lines.append("  " + r["url"] + " | status=" + str(r["status"]) + " | ok=" + str(r["ok"]) + " | " + r["message"])
lines.append("")
lines.append("Port checks:")
for r in port_results:
    lines.append("  " + r["host"] + ":" + str(r["port"]) + " | ok=" + str(r["ok"]) + " | " + r["message"])


# Write the report
report_path = "reports/health_checks.txt"
try:
    f = open(report_path, "w", encoding="utf-8")
    for line in lines:
        f.write(line + "\n")
    f.close()
    print("Report written to", report_path)
except FileNotFoundError:
    print("Could not write report. Make sure the 'reports' folder exists.")