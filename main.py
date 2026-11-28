import json
import random

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("single.json", "r", encoding="utf-8") as file:
    fb = json.load(file)

last_resort = ["a", "the", "over", "of", "from"]

first = input("Enter first of the two words: ").lower()
second = input("Enter second of the two words: ").lower()
final = [first, second]

def generate(first, second):
    for i in range(50):
        try:
            highest = random.choice(list(data[f"{first} {second}"]))
        except KeyError:
            try:
                highest = random.choice(list(fb[second]))
            except KeyError:
                highest = random.choice(last_resort)
        final.append(highest)
        tmp = second
        second = highest
        first = tmp

    return " ".join(final)

print(generate(first, second))
