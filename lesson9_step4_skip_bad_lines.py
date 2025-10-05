# Goal: read lines, count "slow" ones, skip bad lines safely, and count how many were bad.

log_path = "data/sample_logs/app_bad.log"
latency_warn_ms = 200

f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

slow_count = 0
bad_lines = 0

for line in lines:
    text = line.strip()
    if text == "":
        # empty line, skip it
        bad_lines = bad_lines + 1
        continue

    parts = text.split()

    # We expect at least four parts and the last to look like "123ms"
    # If anything goes wrong in this block, we handle it and continue.
    try:
        last_piece = parts[-1]             # may fail if parts is empty
        if not last_piece.endswith("ms"):
            # not the format we expect
            bad_lines = bad_lines + 1
            continue

        number_text = last_piece[:-2]      # strip "ms"
        latency_value = int(number_text)   # may raise ValueError
        if latency_value >= latency_warn_ms:
            slow_count = slow_count + 1
    except (IndexError, ValueError):
        # IndexError → parts[-1] failed, ValueError → int(...) failed
        bad_lines = bad_lines + 1
        # keep going with the next line

print("Slow lines (>= ", latency_warn_ms, "ms):", slow_count)
print("Malformed or unexpected lines skipped:", bad_lines)