# Step 4: Tiny alert rules that return a label and reasons.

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

def evaluate_alerts(error_rate_percent, slow_count, failed_checks,
                    error_rate_limit_percent, slow_limit, check_fail_limit):
    r_ok = error_rate_ok(error_rate_percent, error_rate_limit_percent)
    s_ok = slow_ok(slow_count, slow_limit)
    c_ok = checks_ok(failed_checks, check_fail_limit)

    label = final_label(r_ok, s_ok, c_ok)

    reasons = []
    if not r_ok:
        reasons.append("Error rate " + str(error_rate_percent) + "% >= " + str(error_rate_limit_percent) + "%")
    if not s_ok:
        reasons.append("Slow requests " + str(slow_count) + " > " + str(slow_limit))
    if not c_ok:
        reasons.append("Check failures " + str(failed_checks) + " > " + str(check_fail_limit))

    return {
        "label": label,
        "reasons": reasons
    }

# Try a quick case
print(evaluate_alerts(1.6, 3, 1, 1.0, 0, 0))