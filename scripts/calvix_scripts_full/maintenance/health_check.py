"""Simple backend health check."""

import requests

URL = "http://127.0.0.1:8000/health"

try:
    response = requests.get(URL, timeout=5)
    print("Status:", response.status_code)
    print(response.text)
except Exception as exc:
    print("Health check failed:", exc)
