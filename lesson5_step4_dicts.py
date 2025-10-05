status_counts = {}          # empty dict
status_counts["200"] = 0    # add a key with a starting value
status_counts["500"] = 0

print("Now:", status_counts)
print("Count for 200:", status_counts["200"])

code = "200"
if code in status_counts:
    status_counts[code] = status_counts[code] + 1
else:
    status_counts[code] = 1

print("After one 200:", status_counts)

codes = ["200", "200", "500", "200", "404"]

for i in range(len(codes)):
    c = codes[i]
    if c in status_counts:
        status_counts[c] = status_counts[c] + 1
    else:
        status_counts[c] = 1

print("Final counts:", status_counts)