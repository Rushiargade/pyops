total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

print("Error rate (%):", error_rate_percent)
print("Average latency (ms):", avg_latency_ms)

error_rate_limit_percent = 1.0
latency_warn_ms = 200

is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_latency_ok = avg_latency_ms < latency_warn_ms

if is_error_rate_ok and is_latency_ok:
    print("Service is healthy.")
else:
    print("Service needs attention.")