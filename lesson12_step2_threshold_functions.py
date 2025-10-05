# Step 2: Wrap each rule in a tiny function to avoid repeating logic.

def error_rate_ok(actual_percent, limit_percent):
    return actual_percent < limit_percent

def slow_ok(slow_count, slow_limit):
    return slow_count <= slow_limit

def checks_ok(failed, fail_limit):
    return failed <= fail_limit

def final_label(is_error_ok, is_slow_ok, is_checks_ok):
    if is_error_ok and is_slow_ok and is_checks_ok:
        return "OK"
    elif (not is_error_ok) and (not is_slow_ok) and (not is_checks_ok):
        return "ALERT"
    else:
        return "WARN"

# Try the functions with sample values
rate = 1.6
slow = 3
fails = 1

rate_limit = 1.0
slow_limit = 0
fail_limit = 0

r_ok = error_rate_ok(rate, rate_limit)
s_ok = slow_ok(slow, slow_limit)
c_ok = checks_ok(fails, fail_limit)
label = final_label(r_ok, s_ok, c_ok)

print("error_rate_ok:", r_ok, "| slow_ok:", s_ok, "| checks_ok:", c_ok, "| label:", label)