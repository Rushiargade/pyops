def error_count(total_requests, successful_requests):
    return total_requests - successful_requests

def error_rate_percent(total_requests, successful_requests):
    count = error_count(total_requests, successful_requests)
    return (count / total_requests) * 100

def latency_ok(avg_latency_ms, latency_warn_ms):
    return avg_latency_ms < latency_warn_ms

def error_rate_ok(actual_percent, limit_percent):
    return actual_percent < limit_percent

def health_label(is_latency_ok, is_error_ok):
    # Decide OK / WARN / ALERT based on the two booleans
    if (not is_latency_ok) and (not is_error_ok):
        return "ALERT"
    elif (not is_latency_ok) or (not is_error_ok):
        return "WARN"
    else:
        return "OK"
    
service_name = "api"

total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

latency_warn_ms = 200
error_rate_limit_percent = 1.0

rate = error_rate_percent(total_requests, successful_requests)
lat_ok = latency_ok(avg_latency_ms, latency_warn_ms)
err_ok = error_rate_ok(rate, error_rate_limit_percent)
label = health_label(lat_ok, err_ok)

print("----- PyOps Snapshot (functions) -----")
print("Service:", service_name)
print("Errors:", error_count(total_requests, successful_requests))
print("Error rate (%):", rate, "| Limit (%):", error_rate_limit_percent)
print("Avg latency (ms):", avg_latency_ms, "| Warn at (ms):", latency_warn_ms)
print("STATUS:", label)

print("----- Cycles -----")
base_total = 1000
base_success = 985
base_latency = 160.0

for i in range(4):
    tot = base_total
    suc = base_success + i
    lat = base_latency + (i * 15.0)

    r = error_rate_percent(tot, suc)
    l_ok = latency_ok(lat, latency_warn_ms)
    e_ok = error_rate_ok(r, error_rate_limit_percent)
    lab = health_label(l_ok, e_ok)

    print("Cycle", i, "| latency:", lat, "| error %:", r, "|", lab)