for i in range(3):
    print("Health check #", i)

    latency_warn_ms = 200
base_latency = 150.0

for i in range(5):
    simulated_latency = base_latency + (i * 25.0)  # grows by 25ms each time
    is_latency_ok = simulated_latency < latency_warn_ms
    print("Check", i, "latency:", simulated_latency, "OK?", is_latency_ok)