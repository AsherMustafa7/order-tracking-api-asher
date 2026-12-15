import requests
import inspect
response = requests.post(
    "https://httpbin.org/post",
    json={
        "awb": "AWB1"
    },
    timeout=5
)

print(response.json()["json"])
print(response)
print(inspect.getsource(type(response).json))