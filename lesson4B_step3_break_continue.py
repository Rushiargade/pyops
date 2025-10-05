latency_warn_ms = 200
base_latency = 150.0

for i in range(10):
    simulated_latency = base_latency + (i * 15.0)
    print("Check", i, "latency:", simulated_latency)
    if simulated_latency >= latency_warn_ms:
        print("Too slow. Stop further checks.")
        break  # exit the loop early

print("---- Now demonstrating continue ----")

for i in range(6):
    simulated_latency = base_latency + (i * 20.0)
    if simulated_latency < latency_warn_ms:
        # It's OK; skip detailed printing for this iteration
        continue
    print("Slow check at i =", i, "latency:", simulated_latency)