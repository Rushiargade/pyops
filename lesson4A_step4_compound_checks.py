total_requests = 1000
successful_requests = 985
avg_latency_ms = 210

error_count = total_requests - successful_requests
error_rate_percent = (error_count / total_requests) * 100

error_rate_limit_percent = 1.0
latency_warn_ms = 200

if (error_rate_percent >= error_rate_limit_percent) and (avg_latency_ms >= latency_warn_ms):
    print("Both error rate and latency are bad.")
elif (error_rate_percent >= error_rate_limit_percent) or (avg_latency_ms >= latency_warn_ms):
    print("One of error rate or latency is bad.")
else:
    print("Both error rate and latency are OK.")