import requests

url = 'https://api.chucknorris.io/jokes/random'
response = requests.get(url)
print(response.text)

data = response.json()
print(data['value'])

topic = input("Izvele tematu:")
catjokes = f"https://api.chucknorris.io/jokes/random?category={topic}"
response = requests.get(catjokes)
print(response.text)
data = response.json()
print(data['value'])
