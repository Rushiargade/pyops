class LogRecord:
    def __init__(self, method, path, status, latency_ms):
        self.method = method
        self.path = path
        self.status = status
        self.latency_ms = latency_ms

    def is_slow(self, warn_ms):
        return self.latency_ms >= warn_ms

    def status_bucket(self):
        code = self.status
        if code >= 500:
            return "5xx"
        elif code >= 400:
            return "4xx"
        elif code >= 300:
            return "3xx"
        elif code >= 200:
            return "2xx"
        else:
            return "1xx"

r1 = LogRecord("GET", "/api/products", 200, 45)
print("Record path:", r1.path)
print("Slow at 200ms?", r1.is_slow(200))
print("Status bucket:", r1.status_bucket())

r2 = LogRecord("POST", "/api/checkout", 503, 250)
print("Slow at 200ms?", r2.is_slow(200))
print("Status bucket:", r2.status_bucket())