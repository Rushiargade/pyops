class Config:
    def __init__(self, service_name, error_rate_limit_percent, latency_warn_ms):
        self.service_name = service_name
        self.error_rate_limit_percent = error_rate_limit_percent
        self.latency_warn_ms = latency_warn_ms

    def health_label(self, is_latency_ok, is_error_rate_ok):
        if (not is_latency_ok) and (not is_error_rate_ok):
            return "ALERT"
        elif (not is_latency_ok) or (not is_error_rate_ok):
            return "WARN"
        else:
            return "OK"

class LogRecord:
    def __init__(self, method, path, status, latency_ms):
        self.method = method
        self.path = path
        self.status = status
        self.latency_ms = latency_ms

    def is_slow(self, warn_ms):
        return self.latency_ms >= warn_ms

    def status_bucket(self):
        code = self.status
        if code >= 500:
            return "5xx"
        elif code >= 400:
            return "4xx"
        elif code >= 300:
            return "3xx"
        elif code >= 200:
            return "2xx"
        else:
            return "1xx"
        
entries = [
    ("GET", "/health", 200, 12),
    ("GET", "/api/products", 200, 45),
    ("GET", "/api/cart", 200, 210),
    ("POST", "/api/checkout", 500, 3),
    ("GET", "/api/users", 200, 250),
]

records = []
for i in range(len(entries)):
    t = entries[i]
    rec = LogRecord(t[0], t[1], t[2], t[3])
    records.append(rec)

cfg = Config("api", 1.0, 200)

total = 0
success = 0
slow_total = 0

# count statuses in a dict (review from Lesson 5)
status_counts = {}  # "2xx" -> count

for i in range(len(records)):
    rec = records[i]
    total = total + 1

    # success if 2xx or 3xx
    if rec.status >= 200 and rec.status < 400:
        success = success + 1

    bucket = rec.status_bucket()
    if bucket in status_counts:
        status_counts[bucket] = status_counts[bucket] + 1
    else:
        status_counts[bucket] = 1

    if rec.is_slow(cfg.latency_warn_ms):
        slow_total = slow_total + 1

errors = total - success
error_rate_percent = (errors / total) * 100

is_error_ok = error_rate_percent < cfg.error_rate_limit_percent
is_latency_ok = (slow_total == 0)  # simple rule: no slow requests means latency is OK
label = cfg.health_label(is_latency_ok, is_error_ok)


print("----- PyOps OOP Snapshot -----")
print("Service:", cfg.service_name)
print("Total:", total, "| Success:", success, "| Errors:", errors)
print("Error rate (%):", error_rate_percent, "| Slow requests (>= ", cfg.latency_warn_ms, "ms):", slow_total)
print("Status buckets:", status_counts)
print("STATUS:", label)