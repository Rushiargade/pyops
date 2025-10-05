# Step 1: Start with three numbers and decide simple True/False flags.

# Inputs (pretend these are computed earlier or read from config)
error_rate_percent = 1.6
slow_count = 3
check_failures = 1

# Thresholds you care about for each signal
error_rate_limit_percent = 1.0      # good if below this
slow_limit = 0                      # good if zero slow requests
check_fail_limit = 0                # good if no failed checks

# Turn numbers into True/False flags
is_error_rate_ok = error_rate_percent < error_rate_limit_percent
is_slow_ok = slow_count <= slow_limit
is_checks_ok = check_failures <= check_fail_limit

print("Error rate ok?", is_error_rate_ok)
print("Slow ok?", is_slow_ok)
print("Checks ok?", is_checks_ok)

# Map the three flags to a final label:
# OK when all are True, ALERT when all are False, otherwise WARN.
if is_error_rate_ok and is_slow_ok and is_checks_ok:
    label = "OK"
elif (not is_error_rate_ok) and (not is_slow_ok) and (not is_checks_ok):
    label = "ALERT"
else:
    label = "WARN"

print("FINAL LABEL:", label)