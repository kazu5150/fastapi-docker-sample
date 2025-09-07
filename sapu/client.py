import requests

res = requests.get("http://localhost:8000/")

print("status code: ", res.status_code)
print("response: ", res.json())
