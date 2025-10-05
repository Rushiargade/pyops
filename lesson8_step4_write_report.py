# Step 4: Write a short text report to disk.

report_path = "reports/summary.txt"     # Where we want to write the report.

# Create a few lines of text for the report.
line1 = "PyOps Report"
line2 = "This is a tiny report written by Python."
line3 = "You can attach this file in chats or tickets."

# Open the file for writing ("w"). If the folder exists, this will create/overwrite the file.
f = open(report_path, "w", encoding="utf-8")

# Write each line followed by a newline character so lines break properly.
f.write(line1 + "\n")
f.write(line2 + "\n")
f.write(line3 + "\n")

# Always close the file so the text is saved.
f.close()

print("Report written to", report_path)