# Step 2: Count lines that look like errors (contain the word "ERROR").

log_path = "data/sample_logs/app.log"
f = open(log_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

error_count = 0                      # Start our counter at 0.
for line in lines:                   # Go through each line from the file.
    if "ERROR" in line:              # True if the text ERROR appears in the line.
        error_count = error_count + 1

print("Total error-like lines:", error_count)