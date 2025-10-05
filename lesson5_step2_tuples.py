log_entry = ("GET", "/api/products", 200, 45)  # (method, path, status, latency_ms)
print("Entry:", log_entry)
print("Method:", log_entry[0])
print("Path:", log_entry[1])
print("Status:", log_entry[2])
print("Latency (ms):", log_entry[3])

entries = [
    ("GET", "/health", 200, 12),
    ("GET", "/api/products", 200, 45),
    ("GET", "/api/cart", 200, 210),
    ("POST", "/api/checkout", 500, 3),
    ("GET", "/api/products", 200, 38),
]
print("Total entries:", len(entries))
print("First entry:", entries[0])