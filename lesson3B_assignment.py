deploys_today = 0
print("Start:", deploys_today)

deploys_today += 1
print("After += 1:", deploys_today)

deploys_today += 2
print("After += 2:", deploys_today)

deploys_today -= 1
print("After -= 1:", deploys_today)

avg_latency_ms = 100.0
avg_latency_ms /= 2
print("Latency after /= 2:", avg_latency_ms)

retries_left = 5
retries_left //= 2
print("Retries after //= 2:", retries_left)

requests = 11
requests %= 5
print("Requests %= 5 →", requests)

x = 2
x **= 3
print("x after **= 3:", x)