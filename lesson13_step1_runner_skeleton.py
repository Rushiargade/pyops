# Step 1: A clear execution order with placeholders.

print("PyOps Runner: start")

# 1) Read log and compute metrics
print("Step 1: metrics...")
# later: call a function that returns metrics

# 2) Run health checks
print("Step 2: checks...")
# later: call a function that returns check results

# 3) Evaluate alert rules
print("Step 3: alerts...")
# later: call a function that returns final label and reasons

# 4) Write reports
print("Step 4: write reports...")
# later: write two files under reports/

print("PyOps Runner: done")