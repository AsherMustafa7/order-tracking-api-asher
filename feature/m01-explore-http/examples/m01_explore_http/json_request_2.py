import requests

response = requests.post(
    "https://httpbin.org/post",
    json={
        "awb": "AWB1",
        "status": "IN_TRANSIT",
        "weight": 2.5
    },
    timeout=5
)

print("Status:", response.status_code)
print("Content-Type:", response.request.headers["Content-Type"])
print("JSON received by server:", response.json()["json"])