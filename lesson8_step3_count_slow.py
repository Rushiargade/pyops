# Step 3: Count "slow" lines where the last piece like "210ms" is >= latency_warn_ms.

log_path = "data/sample_logs/app.log"
latency_warn_ms = 200                   # Threshold in milliseconds.

f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

slow_count = 0

for line in lines:
    parts = line.strip().split()        # Split the line by spaces into a list of pieces.
    # We expect the last piece to look like "12ms" or "210ms".
    last_piece = parts[-1]              # The last item in the list.

    # Check that it ends with "ms". If yes, take everything except the last two characters ("ms").
    if last_piece.endswith("ms"):
        number_text = last_piece[:-2]   # Slice off the last 2 characters, leaves digits like "210".
        # Turn text digits into an int so we can compare numbers.
        latency_value = int(number_text)
        if latency_value >= latency_warn_ms:
            slow_count = slow_count + 1

print("Slow lines (latency >= ", latency_warn_ms, "ms):", slow_count)