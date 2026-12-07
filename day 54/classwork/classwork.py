# 1. რიცხვების გაორმაგება
# numbers = [2, 4, 6, 8, 10]
# - გამოიყენე map().
# - თითოეული რიცხვი გაამრავლე 2-ზე.
# - შედეგი შეინახე list-ში.
numbers = [2, 4, 6, 8, 10]

res = list(map(lambda x: x * 2, numbers))

print(res)
# 2. რიცხვებისთვის 5-ის დამატება
# numbers = [10, 20, 30, 40, 50]
# - გამოიყენე map().
# - თითოეულ რიცხვს დაუმატე 5.
# - დაბეჭდე ახალი სია.
numbers = [10, 20, 30, 40, 50]

result = list(map(lambda x: x + 5, numbers))


print(result)
# 3. სახელების დიდი ასოებით დაწერა
# names = ["luka", "nika", "saba", "giorgi"]
# - გამოიყენე map().
# - ყველა სახელი გადაიყვანე დიდ ასოებში (upper()).
names = ["luka", "nika", "saba", "giorgi"]

result = list(map(lambda x: x.upper(), names))

print(result)
# 4. რიცხვების კვადრატი
# numbers = [3, 5, 7, 9, 11]
# - გამოიყენე map().
# - თითოეული რიცხვი აიყვანე კვადრატში.
numbers = [3, 5, 7, 9, 11]

result = list(map(lambda x: x ** 2, numbers))

print(result)

# 5. ცელსიუსიდან ფარენჰაიტში
# celsius = [0, 10, 20, 30, 40]
# - გამოიყენე map().
# - გადაიყვანე თითოეული ტემპერატურა ფარენჰაიტში.

celsius = [0, 10, 20, 30, 40]

result = list(map(lambda x: x * 9/5 + 32, celsius))

print(result)