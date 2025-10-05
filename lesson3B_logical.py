total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

error_rate_limit_percent = 1.0
latency_warn_ms = 200

is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_latency_ok = avg_latency_ms < latency_warn_ms

print("Error rate ok?", is_error_rate_ok)
print("Latency ok?", is_latency_ok)

is_service_healthy = is_error_rate_ok and is_latency_ok
print("Service healthy (AND)?", is_service_healthy)

is_ok_if_either_good = is_error_rate_ok or is_latency_ok
print("At least one check ok (OR)?", is_ok_if_either_good)

print("Not latency ok:", not is_latency_ok)