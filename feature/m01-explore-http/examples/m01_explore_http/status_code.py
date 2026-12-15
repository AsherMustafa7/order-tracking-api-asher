import requests

response = requests.get(
    "https://httpbin.org/status/400",
    timeout=5
)

print(response.status_code)
print(response.ok)
print("this is the text : ", response.text)
print("this is the content : ", response.content)
print("this is the headers : ", response.headers)