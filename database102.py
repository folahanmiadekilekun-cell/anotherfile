import requests
import json
respond = requests.get("https://jsonplaceholder.typicode.com/users")
data = respond.json()
file= open("fire-force.json","w+")
json.dump(data, file, indent=4)
file.seek(0)
saved_data = json.load(file)
print("saved_data")