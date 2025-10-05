# Goal: use else for the "happy path" and finally to guarantee cleanup.

log_path = "data/sample_logs/app.log"
f = None

try:
    f = open(log_path, "r", encoding="utf-8")
except FileNotFoundError:
    print("File not found:", log_path)
else:
    # This runs only if no error happened in try
    lines = f.readlines()
    print("Successfully read", len(lines), "lines.")
finally:
    # This runs whether try succeeded or failed
    if f is not None:
        f.close()