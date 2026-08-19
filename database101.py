file=open("data.json","a+")
file.write('{"name": "John"}')
file.seek(0)
data=file.read()
print(data)

# file=open("store.json","+w")
# file.write('{"name": "Republic", "food": "chicken-wings", "city-location": "Agege", "country": "Nigeria", "workers": 20' \
# ', "items": ["chicken", "beef", "fish", "pork"]}')
# file.seek(0)
# data=file.read()
# print(data)

