# Goal: show a specific except (ValueError) vs a generic except.

text_number = "200"
bad_text_number = "X200"

# Specific catch
try:
    n = int(text_number)               # works
    print("Converted ok:", n)
    m = int(bad_text_number)           # will fail
    print("Converted ok:", m)          # this line won't run
except ValueError:
    print("ValueError: could not convert text to a number. Check your data.")

# Generic catch (use sparingly; specific is better)
try:
    x = int("not a number")            # will fail
    print("Converted ok:", x)
except Exception:
    print("Generic error: something went wrong while converting.")