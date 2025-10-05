total_requests = 1000
successful_requests = 1000

error_count = total_requests - successful_requests
has_errors = error_count > 0

print("Errors:", error_count)

if has_errors:
    print("There are errors to check.")