import requests

r = requests.post(
    "http://127.0.0.1:5000/check",
    json={"password": "Tr9GS7W2"}
)

print(r.json())