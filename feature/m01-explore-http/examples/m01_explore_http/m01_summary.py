import requests

response = requests.post(
    "https://httpbin.org/post",
    headers={
        "X-Client": "courier-sdk/0.1"
    },
    json={
        "awb": "AWB1001",
        "status": "IN_TRANSIT",
        "weight": 2.5
    },
    timeout=5
)

# 1. Check status
print("Status:", response.status_code)

# 2. Inspect request headers
print("Request Content-Type:", response.request.headers["Content-Type"])

# 3. Inspect response headers
print("Response Content-Type:", response.headers["Content-Type"])

# 4. Read the JSON response body
print("Received JSON:", response.json()["json"])

# 5. Read the custom request header echoed by httpbin
print("Client:", response.json()["headers"]["X-Client"])