# Step 3A: return booleans based on comparisons

def latency_ok(avg_latency_ms, latency_warn_ms):
    return avg_latency_ms < latency_warn_ms

def error_rate_ok(actual_percent, limit_percent):
    return actual_percent < limit_percent

# Try them
print("Latency OK?", latency_ok(75.5, 200))
print("Error rate OK?", error_rate_ok(1.5, 2.0))

def error_count(total_requests, successful_requests):
    return total_requests - successful_requests

def error_rate_percent(total_requests, successful_requests):
    count = error_count(total_requests, successful_requests)
    return (count / total_requests) * 100

total = 1000
success = 985
avg_ms = 75.5
latency_limit = 200
error_limit = 1.0

rate = error_rate_percent(total, success)
print("Rate:", rate)
print("Latency OK?", latency_ok(avg_ms, latency_limit))
print("Error rate OK?", error_rate_ok(rate, error_limit))