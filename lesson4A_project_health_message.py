service_name = "api"
total_requests = 1000
successful_requests = 985
avg_latency_ms = 220

error_rate_limit_percent = 1.0
latency_warn_ms = 200

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_latency_ok = avg_latency_ms < latency_warn_ms

# Decide a simple status label
# OK  → both checks pass
# WARN → one fails
# ALERT → both fail
if (not is_error_rate_ok) and (not is_latency_ok):
    status_label = "ALERT"
elif (not is_error_rate_ok) or (not is_latency_ok):
    status_label = "WARN"
else:
    status_label = "OK"

print("Service:", service_name)
print("Errors:", error_count, "| Error rate (%):", error_rate_percent)
print("Avg latency (ms):", avg_latency_ms, "| Limits: error <", error_rate_limit_percent, "% and latency <", latency_warn_ms, "ms")
print("STATUS:", status_label)