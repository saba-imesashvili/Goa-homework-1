# 1. შექმენით ორი ადამიანის dictionary, რომელსაც ექნება გაწერილი მათი სახელი, ასაკი და დაბადებისდღის თარიღი
person1 = {
    "name" : "saba",
    "age" : 15,
    "birthday": "2010 წელი 22 სექტემბერი"
}

person2 = {
    "name": "giorgi",
    "age": 14,
    "birthday" : "2011 წელი 28 მაისი",
}

# 2. გამოიტანეთ სათითაოდ ყველა value
print(person1["name"])
print(person1["age"])
print(person1["birthday"])


# 3. აიღეთ dictionary:

stuff = {
    "apples": 50,
    "peaches": 25,
    "bananas": 70,
    "oranges": 5,
}

stuff["apples"] = 100
stuff["oranges"] = 20

print(stuff)

# 4. შექმენით dictionary რომელსაც გადააწოდებთ ოთხ ნებისმიერ საჭმელს, იტერაციით გადაუარეთ მთლიან dictionary-ს და გამოიტანეთ item-ები მსგავსი ფორმატით:
foods = {
    "pizza": 15,
    "burgeri": 10,
    "khinkali": 2,
    "shwarma": 12,
}

for item  in foods.items():
    print(item, "costs", )