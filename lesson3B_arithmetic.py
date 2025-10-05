total_requests = 1000
successful_requests = 985
avg_latency_ms = 75.5

print("Total:", total_requests)
print("Success:", successful_requests)
print("Avg latency (ms):", avg_latency_ms)

error_count = total_requests - successful_requests
print("Errors:", error_count)

error_rate_percent = (error_count / total_requests) * 100
print("Error rate (%):", error_rate_percent)

a = 10
b = 3
print("a+b:", a + b)     # 13
print("a-b:", a - b)     # 7
print("a*b:", a * b)     # 30
print("a/b:", a / b)     # 3.3333333333333335
print("a//b:", a // b)   # 3
print("a%b:", a % b)     # 1
print("a**b:", a ** b)   # 1000