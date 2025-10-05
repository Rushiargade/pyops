slow_count = 0
cycles = 5
latency_warn_ms = 200
base_latency = 160.0

for i in range(cycles):
    simulated_latency = base_latency + (i * 18.0)
    if simulated_latency >= latency_warn_ms:
        slow_count = slow_count + 1
    print("Cycle", i, "latency:", simulated_latency)
print("Total slow cycles:", slow_count, "out of", cycles)