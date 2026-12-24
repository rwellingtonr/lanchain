import requests

from notebooks.configs import API_KEY

url = "https://api.groq.com/openai/v1/models"

headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

response = requests.get(url, headers=headers)

print(response.json())
