from prometheus_client import Counter, start_http_server

REQUEST_COUNTER = Counter("requests_total", "Total API requests")

def start_monitoring(port=8001):
    start_http_server(port)
