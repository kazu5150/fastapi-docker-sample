import requests

res = requests.get("http://localhost:8000/items?skip=0&limit=10")

print("status code: ", res.status_code)
print("response: ", res.text)