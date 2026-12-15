import requests

response = requests.get(
    "https://httpbin.org/headers",
    headers={
        "X-Client": "courier-sdk/0.1",
        "Asher-Mustafa": "Asher Mustafa"
    },
    timeout=5
)

print(response.json()["headers"]["X-Client"])
print(response.json()["headers"]["Asher-Mustafa"])
# it also some default headers like 
# GET /headers HTTP/1.1
# Host: httpbin.org
# X-Client: courier-sdk/0.1
# User-Agent: python-requests/...
# Accept-Encoding: gzip, deflate
# Accept: */*
# Connection: keep-alive
print("Response Header through json() method : \n")
print(response.json()["headers"])

print(response.json())
# {
# 'headers': 
    # {'Accept': '*/*', 
    # 'Accept-Encoding': 'gzip, deflate', 
    # 'Asher-Mustafa': 'Asher Mustafa', 
    # 'Host': 'httpbin.org', 
    # 'User-Agent': 'python-requests/2.34.2', 
    # 'X-Client': 'courier-sdk/0.1'}
# }

print("----------------------------------------------------")
print("REQUEST HEADERS:")
print(response.request.headers)

print("\nRESPONSE HEADERS:")
print(response.headers)

print("\nRESPONSE BODY:")
print(response.text)

print("Mai ek maam karta hu na response hi print kar deta hu : \n\n\n")
print(response)


# please remember that if the http bin is sending this 
# HTTP/1.1 200 OK
# Content-Type: application/json
# Content-Length: 45

# {
#     "message": "Hello Asher",
#     "status": "success"
# }
# Then the response.json will only convert this part
#{
#     "message": "Hello Asher",
#     "status": "success"
#}