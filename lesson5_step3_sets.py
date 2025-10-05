unique_paths = set()
print("Start:", unique_paths)

unique_paths.add("/health")
unique_paths.add("/api/products")
unique_paths.add("/api/products")  # duplicate on purpose
unique_paths.add("/api/cart")
print("Unique paths now:", unique_paths)
print("How many unique paths?", len(unique_paths))

entries = [
    ("GET", "/health", 200, 12),
    ("GET", "/api/products", 200, 45),
    ("GET", "/api/cart", 200, 210),
    ("POST", "/api/checkout", 500, 3),
    ("GET", "/api/products", 200, 38),
]

for i in range(len(entries)):
    path = entries[i][1]   # second field in the tuple
    unique_paths.add(path)

print("Unique paths after scanning entries:", unique_paths)