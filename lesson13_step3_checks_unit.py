# Step 3: One function that runs simulated checks and returns counts.

# Simulated data (same shapes as Lesson 11)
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

    # Count totals and failures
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

# Try it quickly
print(run_checks())