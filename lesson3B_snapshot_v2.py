service_name = "api"
total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

error_rate_limit_percent = 1.0
latency_warn_ms = 200

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

print("Service:", service_name)
print("Errors:", error_count, "| Error rate (%):", error_rate_percent)
print("Avg latency (ms):", avg_latency_ms)

is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_latency_ok = avg_latency_ms < latency_warn_ms
print("Error rate ok?", is_error_rate_ok)
print("Latency ok?", is_latency_ok)

is_service_healthy = is_error_rate_ok and is_latency_ok
print("HEALTHY (initial)?", is_service_healthy)

successful_requests += 1
total_requests += 1

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100
is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_service_healthy_after_update = is_error_rate_ok and is_latency_ok

print("After one more success: error rate (%):", error_rate_percent)
print("HEALTHY (after update)?", is_service_healthy_after_update)