from courier_client.client import FastShipClient

client = FastShipClient.from_env()
objectOfclass=FastShipClient.from_env()
sessionofbject=objectOfclass.session
print(dir(sessionofbject))

response1=client.request("GET", "https://httpbin.org/get")
print("Status:", response1.status_code)
print("Request successful:", response1.ok)
print("Timeout configuration:", client.timeout)
# printing the session timeout configuration


response2=client.request("POST", "https://httpbin.org/post", timeout=(4.05, 10))
print("Status:", response2.status_code)
print("Request successful:", response2.ok)
print("Timeout configuration:", client.timeout)
