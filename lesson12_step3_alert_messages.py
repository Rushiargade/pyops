# Step 3: Build a small list of messages that explain "why" the label is WARN/ALERT.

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

# Example inputs (you will swap these with real metrics in the project file)
rate = 1.6
slow = 3
fails = 1

rate_limit = 1.0
slow_limit = 0
fail_limit = 0

messages = []   # collect human-readable reasons

# Evaluate each rule and append reasons when something is not OK
if not error_rate_ok(rate, rate_limit):
    messages.append("Error rate " + str(rate) + "% >= limit " + str(rate_limit) + "%")

if not slow_ok(slow, slow_limit):
    messages.append("Slow requests " + str(slow) + " > limit " + str(slow_limit))

if not checks_ok(fails, fail_limit):
    messages.append("Health-check failures " + str(fails) + " > limit " + str(fail_limit))

# Compute the final label from the three booleans
label = final_label(
    error_rate_ok(rate, rate_limit),
    slow_ok(slow, slow_limit),
    checks_ok(fails, fail_limit)
)

print("LABEL:", label)
print("Reasons:")
for i in range(len(messages)):
    print(" -", messages[i])