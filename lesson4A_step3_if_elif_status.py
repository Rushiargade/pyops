status_code = 503
print("Status:", status_code)

if status_code >= 500:
    print("Server error (5xx).")
elif status_code >= 400:
    print("Client error (4xx).")
elif status_code >= 300:
    print("Redirect (3xx).")
elif status_code >= 200:
    print("Success (2xx).")
else:
    print("Informational (<200).")