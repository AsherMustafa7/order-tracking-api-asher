import requests

response = requests.post(
    "https://httpbin.org/post",
    
    data={
        "awb": "AWB2"
    },
    timeout=5
)

print(response.json()["json"])
print(response.json()["data"])
print(response.json()["form"])
  # This will raise an error since response.json()["json"] is None





# 2. When you use only data=
# response = requests.post(    "https://httpbin.org/post",    data={"awb": "AWB2"},    timeout=5)



# This behaves differently.

# When you pass a dictionary to data=, requests normally encodes it as form data.

# The outgoing request is conceptually:
# POST /post HTTP/1.1
# Content-Type: application/x-www-form-urlencoded

# awb=AWB2


# httpbin receives form data, not JSON.

# Its response contains:
# {
#     "form": {
#         "awb": "AWB2"
#     },
#     "json": null,
#     "data": ""
# }
# ----------------------------------------------------------------------------------------------------------------------------------
# When you use both json= and data=
# Now let's look at your most interesting experiment:
# response = requests.post(    "https://httpbin.org/post",    json={"awb": "AWB1"},    data={"awb": "AWB2"},    timeout=5)



# Here is what happens.

# The requests library gives precedence to the supplied data parameter when it is non-empty. The json parameter is not used to construct the request body.

# Therefore, the actual request is effectively:
# POST /post HTTP/1.1
# Content-Type: application/x-www-form-urlencoded

# awb=AWB2


# httpbin receives form data, not JSON.

# Its response has these relevant fields:
# {
#     "form": {
#         "awb": "AWB2"
#     },
#     "json": null,
#     "data": ""
# }


# That's why you get:
# None


# You were printing:
# print(response.json()["json"])print(response.json()["data"])



# But the actual value is under form:
# print(response.json()["form"])



# Output:
# {'awb': 'AWB2'}