# Step 2A: a tiny "TCP port open?" simulator.

# Pretend these are hosts and ports that were reachable last time.
# True means the port is open, False means closed.
port_open_map = {
    ("db.internal", 5432): True,
    ("cache.internal", 6379): True,
    ("legacy.internal", 3306): False
}

def port_check_sim(host, port):
    """
    Return a result dictionary for a simulated TCP port check.
    """
    result = {
        "host": host,
        "port": port,
        "ok": False,
        "message": ""
    }

    key = (host, port)
    if key in port_open_map:
        is_open = port_open_map[key]
        result["ok"] = is_open
        result["message"] = "Port open" if is_open else "Port closed"
    else:
        result["message"] = "Host/port not found in simulator"

    return result

print(port_check_sim("db.internal", 5432))
print(port_check_sim("legacy.internal", 3306))