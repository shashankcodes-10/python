import requests

api_url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url=api_url)

print(response.json())