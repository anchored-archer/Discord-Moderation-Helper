import requests

url = "http://0.0.0.0:8000/requests/"
data = {"message": "this is a test message"}

response = requests.post(url, json=data)

print(response.json())