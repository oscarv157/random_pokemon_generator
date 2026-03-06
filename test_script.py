import requests

url = "https://pokeapi.co/api/v2/pokemon/mew"

response = requests.get(url)

print(response)

data = response.json()

print(data["forms"])