# Step 1A: define a simple function that returns a greeting
def make_greeting(name):
    # name is an input (parameter)
    message = "Hello, " + name
    return message  # the result that comes back to the caller

# Call the function and print the result
g = make_greeting("SRE team")
print(g)

print(make_greeting("CloudKart"))
print(make_greeting("Ops"))