service_name = "api"

# Starting values that we'll vary per cycle
base_total_requests = 1000
base_successful_requests = 985
base_latency_ms = 160.0

# Thresholds (same idea as Part A)
error_rate_limit_percent = 1.0
latency_warn_ms = 200

# How many cycles to simulate
cycles = 6

# Counters for statuses
ok_count = 0
warn_count = 0
alert_count = 0

for i in range(cycles):
    # Simulate changes over time:
    total_requests = base_total_requests
    successful_requests = base_successful_requests + i   # tiny improvement each cycle
    avg_latency_ms = base_latency_ms + (i * 12.0)        # latency trends upward

    error_count = total_requests - successful_requests
    error_rate_percent = (error_count / total_requests) * 100

    is_error_rate_ok = error_rate_percent < error_rate_limit_percent
    is_latency_ok = avg_latency_ms < latency_warn_ms

    # Decide label for this cycle (same rules you used in Part A)
    if (not is_error_rate_ok) and (not is_latency_ok):
        status_label = "ALERT"
        alert_count = alert_count + 1
    elif (not is_error_rate_ok) or (not is_latency_ok):
        status_label = "WARN"
        warn_count = warn_count + 1
    else:
        status_label = "OK"
        ok_count = ok_count + 1

    print("Cycle", i, "|",
          "latency:", avg_latency_ms,
          "| error %:", error_rate_percent,
          "| status:", status_label)
    
print("----- Summary for", service_name, "-----")
print("OK:", ok_count, "| WARN:", warn_count, "| ALERT:", alert_count, "| Total cycles:", cycles)    