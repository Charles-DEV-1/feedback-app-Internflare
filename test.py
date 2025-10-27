import requests

BASE = "http://127.0.0.1:5000"

data = {
    "content": "I like internflare"
}

response = requests.post(BASE + "/feedback", json=data)
print(response.json())
