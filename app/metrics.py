from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["path", "method"])
REQUEST_LATENCY = Histogram("http_request_duration_seconds", "Request latency", ["path", "method"])
PREDICT_ERRORS = Counter("predict_errors_total", "Total predict errors")
