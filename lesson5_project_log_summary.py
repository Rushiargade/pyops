# Simulated log entries: (method, path, status, latency_ms)
entries = [
    ("GET", "/health", 200, 12),
    ("GET", "/api/products", 200, 45),
    ("GET", "/api/cart", 200, 210),
    ("POST", "/api/checkout", 500, 3),
    ("GET", "/api/products", 200, 38),
    ("GET", "/api/users", 200, 250),
]

latency_warn_ms = 200

unique_paths = set()
status_counts = {}              # e.g., "200" -> count
slow_by_endpoint = {}           # e.g., "/api/cart" -> count of slow requests
slow_total = 0

for i in range(len(entries)):
    method = entries[i][0]
    path = entries[i][1]
    status = entries[i][2]
    latency_ms = entries[i][3]

    # unique endpoints
    unique_paths.add(path)

    # status counts (dictionary)
    status_text = str(status)   # use text keys for consistency
    if status_text in status_counts:
        status_counts[status_text] = status_counts[status_text] + 1
    else:
        status_counts[status_text] = 1

    # slow counts overall and by endpoint
    if latency_ms >= latency_warn_ms:
        slow_total = slow_total + 1
        if path in slow_by_endpoint:
            slow_by_endpoint[path] = slow_by_endpoint[path] + 1
        else:
            slow_by_endpoint[path] = 1


print("----- PyOps Simulated Log Summary -----")
print("Unique endpoints:", len(unique_paths), unique_paths)
print("Status counts:", status_counts)
print("Slow requests (>= ", latency_warn_ms, "ms):", slow_total)

# Optional: find the endpoint with the most slow occurrences (no sorting, just track a max)
top_endpoint = None
top_slow_count = -1

for path in slow_by_endpoint:
    count = slow_by_endpoint[path]
    if count > top_slow_count:
        top_slow_count = count
        top_endpoint = path

if top_endpoint is not None:
    print("Endpoint with most slow requests:", top_endpoint, "(", top_slow_count, ")")
else:
    print("No slow endpoints recorded.")