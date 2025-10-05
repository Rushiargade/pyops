# Lesson 3 (Part A) — Variables & Data Types
# Purpose: learn variables, safe names, and four core types (int, float, str, bool).
# Only print(), assignment, and simple conversions. No conditionals, loops, or functions.

# Variables & naming
team_name = "Cloud_Ops"              # str
deploys_today = 3              # int
avg_latency_ms = 75.5          # float
is_green_live = False          # bool

print("Team:", team_name)
print("Deploys today:", deploys_today)
print("Average latency (ms):", avg_latency_ms)
print("Green live?:", is_green_live)

# Reassignment (keep meaning consistent)
avg_latency_ms = 82.0
print("Updated avg latency (ms):", avg_latency_ms)

# Four types (quick tour)
requests = 1000                # int
error_rate_percent = 0.8       # float
service_name = "api"           # str
is_healthy = True              # bool

print(requests, error_rate_percent, service_name, is_healthy)

# Conversions (only when safe/needed)
text_threshold = "200"         # looks numeric
latency_warn_ms = int(text_threshold)
print("Latency warn (ms):", latency_warn_ms)

errors = 5
message = "Errors: " + str(errors)
print(message)