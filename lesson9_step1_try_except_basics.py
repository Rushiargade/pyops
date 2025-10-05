# Goal: try to open a file that may not exist and handle the error nicely.

log_path = "data/sample_logs/app.log"  # a wrong path on purpose
print("Opening:", log_path)

try:
    f = open(log_path, "r", encoding="utf-8")     # this will fail
    lines = f.readlines()
    f.close()
    print("Read", len(lines), "lines.")
except FileNotFoundError:
    print("Could not open the log file. Please check the path:", log_path)