# 1. შექმენით რიცხვების მასივი შემდეგ გამოყენეთ filter ფუნქცია და დაბეჭდეთ მცოლოდ დადებითი რიცხვები 
numbers = [-5, 10, -3, 7, 1, 15, -8, 20]

positive = list(filter(lambda x: x > 0, numbers))

print(positive)
# 2. შექმენი ობიექცი სადაც იქნებვა name age filter ფუნქციის გამოყენებით დამოიტანეთ ყველა user ი რომელის ასაკი არის 18 ტოლი ან მეტი (ახენით როგორ მუშაობს კოდი)
users= [
    {"name": "saba", "age": 16}
    {"name": "luka", "age": 20}
    {"name": "mate", "age": 17}
    {"name": "aleko", "age": 15}
]

adults = list(filter(lambda useer: users["age"] >= 18, users))

print(adults)

# 3. შექმენით ორი სია მოსწავლეების სახელები და ნიშნები შემდეგ გამოიტენეთ zip რათა გამოიტენოთ თითოეული მოსწავლის სახელი და მისი ქულა
names = ["saba" "giotgi" "luka"]
grades = [10, 9, 8, 7]

result = list(zip(names, grades))

print(result)
# 4. შექმენით ორი სია პროდუქტი და ფასი გამოიყენეთ zip() და for loop რათა გამოიტანოთ თითოეული პროდუქტის სახელი და ფასი

# მაგ: Phone costs 500 GEL
product = ["phone", "laptop", "tablet"]
prices = [500, 1500, 300]

for product, prices in zip (product, prices):
    print(f"{product} costs {prices} gel")

# 5. კონტარებით ახსენით zip() და  რა განსხავება map ს და  filter ს შორის, 

# map
numbers = [1, 2, 3, 4, 5,]
result = list(map(lambda x: x * 2, numbers))

print(result)

# zip
names = ["saba" "nika"]
ages = [18, 20]

print (list(zip(names, ages)))

# filter
numbers = [1, 2, 3, 4, 5,]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)