# Project: robust log -> summary -> report
# 1) Open log safely
# 2) Count error-like lines and slow lines
# 3) Skip malformed lines, count them
# 4) Write a report safely

log_path = "data/sample_logs/app_bad.log"    # try switching to app.log later
report_path = "reports/log_summary_safe.txt"
latency_warn_ms = 200

# Step 1: open the log safely and read lines
f = None
lines = None

print("Opening:", log_path)
try:
    f = open(log_path, "r", encoding="utf-8")
    lines = f.readlines()
    print("Read", len(lines), "lines.")
except FileNotFoundError:
    print("ERROR: Log file not found:", log_path)
    # Since there is no data to process, stop the script early
    # by not continuing to the next steps.
else:
    print("Proceeding to compute summary...")
finally:
    if f is not None:
        f.close()
        print("Log file closed.")

# Guard: only proceed if we actually have lines
if lines is None:
    # nothing else to do
    # show a friendly hint and exit
    print("Hint: create the log file or fix the path, then run again.")
else:
    # Step 2 and 3: process lines
    error_count = 0
    slow_count = 0
    bad_lines = 0

    for line in lines:
        text = line.strip()
        if text == "":
            bad_lines = bad_lines + 1
            continue

        # Count error-like lines
        if "ERROR" in text:
            error_count = error_count + 1

        parts = text.split()
        try:
            # Expect latency as the last "123ms"
            last_piece = parts[-1]
            if not last_piece.endswith("ms"):
                bad_lines = bad_lines + 1
                continue
            latency_value = int(last_piece[:-2])
            if latency_value >= latency_warn_ms:
                slow_count = slow_count + 1
        except (IndexError, ValueError):
            bad_lines = bad_lines + 1
            # keep going

    # Step 4: write the report safely
    header = "PyOps Safe Log Summary"
    line_a = "Log file: " + log_path
    line_b = "Total lines: " + str(len(lines))
    line_c = "Error-like lines: " + str(error_count)
    line_d = "Slow lines (>= " + str(latency_warn_ms) + "ms): " + str(slow_count)
    line_e = "Malformed lines skipped: " + str(bad_lines)

    rf = None
    print("Writing report to:", report_path)
    try:
        rf = open(report_path, "w", encoding="utf-8")
        rf.write(header + "\n")
        rf.write(line_a + "\n")
        rf.write(line_b + "\n")
        rf.write(line_c + "\n")
        rf.write(line_d + "\n")
        rf.write(line_e + "\n")
    except Exception:
        print("ERROR: Could not write the report. Check the reports folder and permissions.")
    else:
        print("Report written successfully.")
    finally:
        if rf is not None:
            rf.close()
            print("Report file closed.")