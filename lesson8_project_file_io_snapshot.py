# Project: Read log file -> compute error_count and slow_count -> write a text report.

log_path = "data/sample_logs/app.log"
report_path = "reports/log_summary.txt"
latency_warn_ms = 200

# 1) Read all lines from the log file.
f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

# 2) Compute error_count and slow_count.
error_count = 0
slow_count = 0

for line in lines:
    # Count error-like lines.
    if "ERROR" in line:
        error_count = error_count + 1

    # Count slow lines by looking at the last piece like "210ms".
    parts = line.strip().split()
    last_piece = parts[-1]
    if last_piece.endswith("ms"):
        number_text = last_piece[:-2]    # e.g., "210"
        latency_value = int(number_text)
        if latency_value >= latency_warn_ms:
            slow_count = slow_count + 1

# 3) Prepare lines for the report.
header = "PyOps Log Summary"
line_a = "Log file: " + log_path
line_b = "Error-like lines: " + str(error_count)
line_c = "Slow lines (>= " + str(latency_warn_ms) + "ms): " + str(slow_count)

# 4) Write the report to disk.
f = open(report_path, "w", encoding="utf-8")
f.write(header + "\n")
f.write(line_a + "\n")
f.write(line_b + "\n")
f.write(line_c + "\n")
f.close()

print("Summary written to", report_path)