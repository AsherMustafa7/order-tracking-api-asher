import os

token = os.getenv("FASTSHIP_TOKEN")

print("Token configured:", token is not None)
print("Token length:", len(token) if token else 0)
print("Token value:", token)