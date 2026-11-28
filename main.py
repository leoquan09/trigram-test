import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

first = input("Enter first of the two words: ").lower()
second = input("Enter second of the two words: ").lower()

for i in range(10):
    try:
        highest = max(data[f"{first} {second}"], key=data[f"{first} {second}"].get)
    except KeyError:
        highest = 'the'
    print(highest)
    tmp = second
    second = highest
    first = tmp
