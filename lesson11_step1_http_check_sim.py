# Step 1A: a tiny "HTTP GET" simulator that returns what a real check would return.

# Pretend these are services and the status code they returned last time.
# In real life, this would come from the network. Here it's just a dictionary.
last_seen_status = {
    "https://shop.example.com/health": 200,
    "https://shop.example.com/api/status": 200,
    "https://pay.example.com/health": 503,
}

def http_check_sim(url, expected_min=200, expected_max=399):
    """
    Return a result dictionary for a simulated HTTP check.
    expected_min and expected_max define the OK range of status codes.
    """
    # Default result
    result = {
        "url": url,
        "ok": False,
        "status": None,
        "message": ""
    }

    # Look up the last seen status in our fake data
    if url in last_seen_status:
        status = last_seen_status[url]
        result["status"] = status

        # Decide if the status is within the OK range
        if status >= expected_min and status <= expected_max:
            result["ok"] = True
            result["message"] = "HTTP OK"
        else:
            result["ok"] = False
            result["message"] = "HTTP not OK"
    else:
        # Unknown URL in our fake world
        result["message"] = "URL not found in simulator"

    return result

# Try the function with two URLs
r1 = http_check_sim("https://shop.example.com/health")
r2 = http_check_sim("https://pay.example.com/health")

print(r1)
print(r2)