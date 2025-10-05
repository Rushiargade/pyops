class Config:
    def __init__(self, service_name, error_rate_limit_percent, latency_warn_ms):
        self.service_name = service_name
        self.error_rate_limit_percent = error_rate_limit_percent
        self.latency_warn_ms = latency_warn_ms

    def health_label(self, is_latency_ok, is_error_rate_ok):
        if (not is_latency_ok) and (not is_error_rate_ok):
            return "ALERT"
        elif (not is_latency_ok) or (not is_error_rate_ok):
            return "WARN"
        else:
            return "OK"
        
cfg = Config("api", 1.0, 200)
print("Service:", cfg.service_name)
print("Error rate limit (%):", cfg.error_rate_limit_percent)
print("Latency warn (ms):", cfg.latency_warn_ms)

# simulate a decision
print("Label when both OK:", cfg.health_label(True, True))
print("Label when one fails:", cfg.health_label(True, False))
print("Label when both fail:", cfg.health_label(False, False))


cfg.latency_warn_ms = 180
print("New latency warn (ms):", cfg.latency_warn_ms)
print("Label if latency now fails:", cfg.health_label(False, True))