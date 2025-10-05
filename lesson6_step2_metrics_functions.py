def error_count(total_requests, successful_requests):
    count = total_requests - successful_requests
    return count

def error_rate_percent(total_requests, successful_requests):
    # reuse error_count to avoid duplicating the formula
    count = error_count(total_requests, successful_requests)
    rate = (count / total_requests) * 100
    return rate

# Try them
total = 1000
success = 985
print("Errors:", error_count(total, success))
print("Error rate (%):", error_rate_percent(total, success))

total = 1000
success = 980
print("Errors:", error_count(total, success))
print("Error rate (%):", error_rate_percent(total, success))