# Step 3A: combine simulated HTTP and port checks and compute a label.

# Recreate the two simulators in this file so it runs independently.

last_seen_status = {
    "https://shop.example.com/health": 200,
    "https://shop.example.com/api/status": 200,
    "https://pay.example.com/health": 503,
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

port_open_map = {
    ("db.internal", 5432): True,
    ("cache.internal", 6379): True,
    ("legacy.internal", 3306): False
}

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

# Define the checks we want to run for this "release".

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


# Run all checks and collect results.

http_results = []   # list of dicts
port_results = []   # list of dicts

for i in range(len(http_targets)):
    url = http_targets[i]
    http_results.append(http_check_sim(url))

for i in range(len(port_targets)):
    host, port = port_targets[i]
    port_results.append(port_check_sim(host, port))

# Decide an overall label based on pass/fail counts.

total_checks = 0
failed_checks = 0

# Count HTTP
for i in range(len(http_results)):
    total_checks = total_checks + 1
    if not http_results[i]["ok"]:
        failed_checks = failed_checks + 1

# Count Ports
for i in range(len(port_results)):
    total_checks = total_checks + 1
    if not port_results[i]["ok"]:
        failed_checks = failed_checks + 1

if failed_checks == 0:
    label = "OK"
elif failed_checks == total_checks:
    label = "ALERT"
else:
    label = "WARN"

print("Checks run:", total_checks, "| Failed:", failed_checks, "| LABEL:", label)

# Also print each failing item for visibility
print("--- Failing checks ---")
for r in http_results:
    if not r["ok"]:
        print("HTTP:", r["url"], "| status:", r["status"], "|", r["message"])

for r in port_results:
    if not r["ok"]:
        print("PORT:", r["host"], r["port"], "|", r["message"])