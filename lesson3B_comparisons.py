total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

print("Error count:", error_count)
print("Error rate (%):", error_rate_percent)
print("Avg latency (ms):", avg_latency_ms)

error_rate_limit_percent = 1.0
latency_warn_ms = 200

print("Is error rate < limit?", error_rate_percent < error_rate_limit_percent)
print("Is error rate == limit?", error_rate_percent == error_rate_limit_percent)
print("Is error rate >= 0.5?", error_rate_percent >= 0.5)

print("Is latency < warn?", avg_latency_ms < latency_warn_ms)
print("Is latency >= warn?", avg_latency_ms >= latency_warn_ms)
print("Does latency equal 200?", avg_latency_ms == 200)