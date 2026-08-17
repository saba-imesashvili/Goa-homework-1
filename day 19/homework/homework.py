car = {
    "type": "bmw",
    "model": "m4",
    "color": "green"
}

for value in car.values():
    print(value)


car = {
    "type": "mersedes",
    "model": "cls",
    "color": "white"
}

car["year"] = 2020
print(car)


# 7. მიიღეთ მსგავსი output-ი (რა ინფორმაციასაც მოიცავს)
car = {
    "type": "Fiat",
    "model": "500",
    "color": "white"
}

for key, value in car.items():
    print(f"{key}: {value}")