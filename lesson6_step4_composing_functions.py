def error_count(total_requests, successful_requests):
    return total_requests - successful_requests

def error_rate_percent(total_requests, successful_requests):
    count = error_count(total_requests, successful_requests)
    return (count / total_requests) * 100

def latency_ok(avg_latency_ms, latency_warn_ms):
    return avg_latency_ms < latency_warn_ms

def error_rate_ok(actual_percent, limit_percent):
    return actual_percent < limit_percent

service_name = "api"
total = 1000
success = 985
avg_ms = 75.5
latency_limit = 200
error_limit = 1.0

rate = error_rate_percent(total, success)
is_lat_ok = latency_ok(avg_ms, latency_limit)
is_err_ok = error_rate_ok(rate, error_limit)

# Decide a label
if (not is_lat_ok) and (not is_err_ok):
    status = "ALERT"
elif (not is_lat_ok) or (not is_err_ok):
    status = "WARN"
else:
    status = "OK"

print("Service:", service_name)
print("Errors:", error_count(total, success), "| Error rate (%):", rate)
print("Avg latency (ms):", avg_ms)
print("STATUS:", status)