retries_left = 3
print("Retries left:", retries_left)

while retries_left > 0:
    print("Attempting check. Retries left before attempt:", retries_left)
    # imagine we tried a check here
    retries_left = retries_left - 1

    print("No more retries.")