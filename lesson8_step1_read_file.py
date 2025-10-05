# Step 1: Read a text file line by line and print each line.

log_path = "data/sample_logs/app.log"      # This is where our log file lives.
print("Opening:", log_path)                # Just to show which file we will open.

f = open(log_path, "r", encoding="utf-8")  # open(...) gives us a file object for reading text.
lines = f.readlines()                      # readlines() loads all lines into a list of strings.
f.close()                                   # Close the file as a good habit.

print("Total lines in file:", len(lines))  # Show how many lines we read.

# Loop through the list of lines and print each one with a line number.
line_number = 1
for line in lines:
    print("Line", line_number, "→", line.strip())  # strip() removes the ending newline for neat output.
    line_number = line_number + 1