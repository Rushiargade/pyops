# Goal: read the log file and count how many lines fall into 2xx, 3xx, 4xx, 5xx.

log_path = "data/sample_logs/app.log"

# 1) Read lines
f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

# 2) Prepare a dictionary to count "buckets"
buckets = {}       # example keys: "2xx", "4xx"
# We will add keys when we see them.

# 3) Loop and count
for line in lines:
    parts = line.strip().split()   # expect: ... status latency
    status_text = parts[-2]        # second last piece should be a number like "200"
    status_code = int(status_text) # turn text into number so we can compare

    # Decide the bucket by comparing the number ranges
    if status_code >= 500:
        bucket = "5xx"
    elif status_code >= 400:
        bucket = "4xx"
    elif status_code >= 300:
        bucket = "3xx"
    elif status_code >= 200:
        bucket = "2xx"
    else:
        bucket = "1xx"

    # Increment the count in the dictionary
    if bucket in buckets:
        buckets[bucket] = buckets[bucket] + 1
    else:
        buckets[bucket] = 1

# 4) Print the result
print("Status distribution:", buckets)