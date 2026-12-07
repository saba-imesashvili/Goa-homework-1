# # ნაწილი 1 — map() (1–8)
# # 1. ფასების განახლება
# # შექმენით რიცხვების სია:
# # prices = [120, 250, 80, 450, 600, 35, 900]
# # map()-ის გამოყენებით:
# # - თითოეულ ფასს დაუმატეთ 18%.
# # - მიღებული ფასები დაამრგვალეთ ორ ათწილადამდე.
# # - შედეგი შეინახეთ ახალ სიაში.
# prices = [120, 250, 80, 450, 600, 35, 900]

# prices = list(map(lambda price: round(prices * 0.82, 2), prices))

# print(prices)
# # 2. სტუდენტების ქულები
# # grades = [45, 67, 89, 32, 100, 76, 54]
# # თითოეულ ქულას დაუმატეთ 7, მაგრამ საბოლოო ქულა არ უნდა აღემატებოდეს 100-ს.
# grades = [45, 67, 89, 32, 100, 76, 54]

# grades = list(map(lambda grade: min(grade + 7, 100), grades))
# # 3. ტექსტის გარდაქმნა
# # words = ["python", "javascript", "html", "css", "react"]
# # map()-ის გამოყენებით თითოეული სიტყვა გადააქციეთ შემდეგ ფორმატში:
# # PYTHON - 6 letters
# # JAVASCRIPT - 10 letters
# words = ["python", "javascript", "html", "css", "react"]

# result = list(map(lambda word: f"{word.upper()} - {len(word)} letters", words))

# print(result)
# # 4. რიცხვების გარდაქმნა
# # numbers = [12, 25, 34, 47, 56, 63, 78]
# # თითოეული რიცხვისთვის:
# # - გაამრავლეთ 3-ზე.
# # - დაუმატეთ 10.
# # - გაყავით 2-ზე.
# # ყველაფერი გააკეთეთ ერთი map()-ით.
# numbers = [12, 25, 34, 47, 56, 63, 78]

# result = list(map(lambda x: (x * 3 + 10) / 2, numbers))

# print(result)

# # 5. მომხმარებლების ინფორმაცია
# # users = [
# #     {"name": "Luka", "age": 16},
# #     {"name": "Giorgi", "age": 21},
# #     {"name": "Nika", "age": 19},
# #     {"name": "Saba", "age": 25}
# # ]
# # map()-ის გამოყენებით შექმენით ახალი სია, რომელშიც თითოეული მომხმარებელი იქნება ასეთი ფორმატის:
# # Luka is 16 years old.
# users = [
#     {"name": "Luka", "age": 16},
#     {"name": "Giorgi", "age": 21},
#     {"name": "Nika", "age": 19},
#     {"name": "Saba", "age": 25}
# ]

# result = list(map(lambda user: f"{user['name']} is {user['age']}years old.", users))

# print(result)
# # 6. ტემპერატურის კონვერტაცია

# # temperatures = [0, 10, 20, 30, 40, 100]
# # map()-ის გამოყენებით გადაიყვანეთ თითოეული ტემპერატურა ცელსიუსიდან ფარენჰეიტში.
# # ფორმულა: F = C * 9 / 5 + 32
# temperatures = [0, 10, 20, 30, 40, 100]

# result = list(map(lambda c: c * 9 / 5 + 32, temperatures))

# print(result)
# # 7. სიტყვების სიგრძე
# # words = ["computer", "mouse", "keyboard", "monitor", "python"]
# # map()-ის გამოყენებით შექმენით ახალი სია, რომელშიც თითოეული სიტყვის ნაცვლად იქნება მისი სიგრძე გამრავლებული 2-ზე.
# words = ["computer", "mouse", "keyboard", "monitor", "python"]

# result = list(map(lambda word: len (word), words))

# print(result)
# # 8. პროდუქტების ობიექტები

# products = [
#     {"name": "Phone", "price": 1000},
#     {"name": "Laptop", "price": 2500},
#     {"name": "Mouse", "price": 50}
# ]
# map()-ის გამოყენებით შექმენით ახალი სია, რომელშიც თითოეული პროდუქტის ფასი გაზრდილი იქნება 15%-ით, ხოლო სახელი უცვლელი დარჩება.
# products = [
#     {"name": "Phone", "price": 1000},
#     {"name": "Laptop", "price": 2500},
#     {"name": "Mouse", "price": 50}
# ]

# result = list(map(lambda  products: products["name"], products))

# print(result)

# # ნაწილი 2 — filter() (9–16)
# # 9. რთული რიცხვების ფილტრაცია
# # numbers = [12, 15, 22, 31, 40, 45, 50, 63, 70, 81]
# # გამოიტანეთ მხოლოდ ის რიცხვები, რომლებიც:
# # - 20-ზე მეტია.
# # - 5-ზე იყოფა უნაშთოდ.
# numbers = [12, 15, 22, 31, 40, 45, 50, 63, 70, 81]

# result = list(filter(lambda  x: x > 20 and x % 5 == 0, numbers))

# print(result)

# # 10. სტუდენტების ფილტრაცია
# # students = [
# #     {"name": "Luka", "grade": 85},
# #     {"name": "Nika", "grade": 45},
# #     {"name": "Giorgi", "grade": 92},
# #     {"name": "Saba", "grade": 60},
# #     {"name": "Ana", "grade": 38}
# # ]
# # გამოიტანეთ სტუდენტები, რომელთა ქულა 70-ზე მეტია.
# students = [
#     {"name": "Luka", "grade": 85},
#     {"name": "Nika", "grade": 45},
#     {"name": "Giorgi", "grade": 92},
#     {"name": "Saba", "grade": 60},
#     {"name": "Ana", "grade": 38}
# ]

# result = list(filter(lambda student: student["grade"] >= 70, students))

# print(result)
# # 11. სიტყვების ფილტრაცია
# # words = ["apple", "banana", "kiwi", "strawberry", "pear", "watermelon"]
# # ... (158 lines left)
# words = ["apple", "banana", "kiwi", "strawberry", "pear", "watermelon"]

# result = list(filter(lambda word: word.startswith("a") and len(word) > 5, words))

# print(result)

# # 12. მომხმარებლების ფილტრაცია

# users = [
#     {"name": "Luka", "age": 16, "active": True},
#     {"name": "Nika", "age": 22, "active": False},
#     {"name": "Saba", "age": 19, "active": True},
#     {"name": "Giorgi", "age": 25, "active": True}
# ]

# გამოიტანეთ მხოლოდ ის მომხმარებლები, რომლებიც:
# - 18 წლის ან მეტის არიან.
# - აქტიურები არიან (active == True).
# users = [
#     {"name": "Luka", "age": 16, "active": True},
#     {"name": "Nika", "age": 22, "active": False},
#     {"name": "Saba", "age": 19, "active": True},
#     {"name": "Giorgi", "age": 25, "active": True}
# ]

# result = list(filter(lambda user: user["age"] >= 18 and user["active"] == True, users))

# print(result)

# 13. პროდუქტების ფილტრაცია

# products = [
#     {"name": "Phone", "price": 1000},
#     {"name": "Laptop", "price": 2500},
#     {"name": "Mouse", "price": 50},
#     {"name": "Monitor", "price": 700},
#     {"name": "Keyboard", "price": 120}
# ]

# გამოიტანეთ პროდუქტები, რომელთა ფასი 100-დან 1000-მდეა (ორივე საზღვრის ჩათვლით).
# products = [
#     {"name": "Phone", "price": 1000},
#     {"name": "Laptop", "price": 2500},
#     {"name": "Mouse", "price": 50},
#     {"name": "Monitor", "price": 700},
#     {"name": "Keyboard", "price": 120}
# ]

# result = list(filter(lambda product: 100 <= product["price"] <= 1000, products))

# print(result)
# # 14. რიცხვების განსაკუთრებული ფილტრაცია
# # numbers = [121, 144, 169, 200, 225, 256, 300, 324]
# # გამოიტანეთ მხოლოდ ის რიცხვები, რომელთა კვადრატული ფესვიც მთელი რიცხვია.
# import math
# numbers = [121, 144, 169, 200, 225, 256, 300, 324]

# result = list(filter(lambda num: math.isqrt(num) ** 2 ==num, numbers))

# print(result)
# # 15. ელფოსტის ფილტრაცია

# emails = [
#     "luka@gmail.com",
#     "nika@yahoo.com",
#     "testgmail.com",
#     "saba@gmail.com",
#     "giorgi@outlook.com",
#     "ana@gmail"
# ]

# # გამოიტანეთ მხოლოდ ის ელფოსტები, რომლებიც შეიცავს "@" სიმბოლოს და მთავრდება ".com"-ით.

# emails = [
#     "luka@gmail.com",
#     "nika@yahoo.com",
#     "testgmail.com",
#     "saba@gmail.com",
#     "giorgi@outlook.com",
#     "ana@gmail"
# ]

# result = list(filter(lambda email: "@" in email.endswith(".com"), emails))

# print(result)
# # 16. ბიბლიოთეკის წიგნები
# # books = [
# #     {"title": "Python Basics", "pages": 120, "available": True},
# #     {"title": "JavaScript", "pages": 350, "available": False},
# #     {"title": "HTML Guide", "pages": 80, "available": True},
# #     {"title": "Advanced Python", "pages": 500, "available": True}
# # ]

# # გამოიტანეთ მხოლოდ ის წიგნები, რომლებიც:
# # - ხელმისაწვდომია.
# # - შეიცავს 100-ზე მეტ გვერდს.
# books = [
#     {"title": "Python Basics", "pages": 120, "available": True},
#     {"title": "JavaScript", "pages": 350, "available": False},
#     {"title": "HTML Guide", "pages": 80, "available": True},
#     {"title": "Advanced Python", "pages": 500, "available": True}
# ]

# result = list(filter(lambda book: book["available"] and book["pages"] > 100, books))

# print(result)

# # ნაწილი 3 — zip() (17–21)

# # 17. ხელფასების გამოთვლა

# # employees = ["Luka", "Nika", "Giorgi", "Saba"]
# # salaries = [1500, 2000, 1800, 2500]
# # bonuses = [200, 300, 150, 500]
# # zip()-ის გამოყენებით გააერთიანეთ სამივე სია და გამოთვალეთ თითოეული თანამშრომლის საბოლოო ხელფასი.
# employees = ["Luka", "Nika", "Giorgi", "Saba"]
# salaries = [1500, 2000, 1800, 2500]
# bonuses = [200, 300, 150, 500]

# result = list(zip(employees, salaries, bonuses))

# for name, salary, bonuses in result:
#     total = salary + bonuses
#     print(name, "Total salary:", total)
# # 18. ონლაინ მაღაზია
# # products = ["Phone", "Laptop", "Mouse", "Keyboard"]
# # prices = [1000, 2500, 50, 120]
# # quantities = [2, 1, 5, 3]
# # გააერთიანეთ სამივე სია და გამოთვალეთ თითოეული პროდუქტის საერთო ღირებულება. ბოლოს გამოთვალეთ ყველა პროდუქტის ჯამური ღირებულებაც.
# products = ["Phone", "Laptop", "Mouse", "Keyboard"]
# prices = [1000, 2500, 50, 120]
# quantities = [2, 1, 5, 3]

# result = list(zip(products, prices, quantities))

# for name, price, quantity in result:
#     print(name, "Price:", price, "Quantity:", quantity)


# # 19. გამოცდის შედეგები
# # students = ["Luka", "Nika", "Saba", "Giorgi"]
# # math = [90, 75, 85, 60]
# # python = [85, 95, 70, 80]
# # zip()-ის გამოყენებით გააერთიანეთ მონაცემები და გამოთვალეთ თითოეული სტუდენტის საშუალო ქულა.

# students = ["Luka", "Nika", "Saba", "Giorgi"]

# math = [90, 75, 85, 60]
# python = [85, 95, 70, 80]

# result = list(zip(students, math, python))

# for name, math_grade, python_grade in result:
#     total = math_grade + python_grade
#     print(name, "Total:", total)

# # 20. ორი გუნდის შედარება
# # team_a = [85, 90, 75, 100, 65]
# # team_b = [80, 95, 70, 90, 85]
# # zip()-ის გამოყენებით შეადარეთ გუნდების ქულები თითოეულ რაუნდში და დაბეჭდეთ რომელი გუნდი იგებს კონკრეტულ რაუნდს.
# team_a = [85, 90, 75, 100, 65]
# team_b = [80, 95, 70, 90, 85]

# result = list(zip(team_a, team_b))

# for index, (a, b) in enumerate(result, start=1):
#     if a > b:
#         print(index, "round: Team A wins")
#     elif b > a:
#         print(index, "round: Team B wins")
#     else:
#         print(index, "round: Draw")

# # 21. სამი სიის გაერთიანება
# # names = ["Luka", "Nika", "Saba", "Giorgi"]
# # ages = [16, 20, 17, 23]
# # cities = ["Tbilisi", "Batumi", "Kutaisi", "Zugdidi"]
# # გააერთიანეთ სამივე სია. შემდეგ for ციკლით გამოიტანეთ მხოლოდ იმ ადამიანების ინფორმაცია, რომლებიც 18 წლის ან მეტის არიან.
# names = ["Luka", "Nika", "Saba", "Giorgi"]
# ages = [16, 20, 17, 23] 
# cities = ["Tbilisi", "Batumi", "Kutaisi", "Zugdidi"]

# result = list(zip(names, ages, cities))

# for name, age, city in result:
#     print(name, age, city)


# # ნაწილი 4 — კომბინირებული დავალებები (22–25)

# # 22. map() + filter()
# # numbers = [5, 12, 18, 23, 30, 7, 40, 55, 60]
# # 1) filter()-ის გამოყენებით დატოვეთ მხოლოდ 15-ზე დიდი რიცხვები.
# # 2) map()-ის გამოყენებით თითოეული რიცხვი გაამრავლეთ 2-ზე.
# # 3) შედეგი შეინახეთ ახალ სიაში.

# # 22. map() + filter()

# numbers = [5, 12, 18, 23, 30, 7, 40, 55, 60]

# filtered = list(filter(lambda x: x > 15, numbers))

# result = list(map(lambda x: x * 2, filtered))

# print(result)

# # 23. filter() + map() + zip()
# # names = ["Luka", "Nika", "Giorgi", "Saba", "Ana"]
# # ages = [16, 22, 25, 17, 20]
# # 1) zip()-ით გააერთიანეთ სახელები და ასაკები.
# # 2) filter()-ით დატოვეთ მხოლოდ 18 წლის ან მეტი ასაკის ადამიანები.
# # 3) map()-ით შექმენით ახალი სია შემდეგი ფორმატით:
# # Nika is 22 years old
# # Giorgi is 25 years old
# # Ana is 20 years old
# names = ["Luka", "Nika", "Giorgi", "Saba", "Ana"]
# ages = [16, 22, 25, 17, 20]

# combined = list(zip(names, ages))

# filtered = list(filter(lambda user: user[1] >= 18, combined))

# result = list(map(
#     lambda user: f"{user[0]} is {user[1]} years old",
#     filtered
# ))

# for item in result:
#     print(item)

# # 24. ონლაინ მაღაზიის სისტემა
# # products = [
# #     {"name": "Phone", "price": 1000, "quantity": 5},
# #     {"name": "Laptop", "price": 2500, "quantity": 2},
# #     {"name": "Mouse", "price": 50, "quantity": 20},
# #     {"name": "Monitor", "price": 700, "quantity": 0},
# #     {"name": "Keyboard", "price": 120, "quantity": 10}
# # ]
# # 1) filter()-ით დატოვეთ მხოლოდ ის პროდუქტები, რომელთა რაოდენობა 0-ზე მეტია.
# # 2) map()-ით გამოთვალეთ თითოეული პროდუქტის საერთო ღირებულება (price * quantity).
# # 3) დაბეჭდეთ ყველა პროდუქტის სახელი და საერთო ღირებულება.
# products = [
#     {"name": "Phone", "price": 1000, "quantity": 5},
#     {"name": "Laptop", "price": 2500, "quantity": 2},
#     {"name": "Mouse", "price": 50, "quantity": 20},
#     {"name": "Monitor", "price": 700, "quantity": 0},
#     {"name": "Keyboard", "price": 120, "quantity": 10}
# ]

# filtered = list(filter(lambda x: x["quantity"] > 0, products))

# result = list(map(
#     lambda x: {
#         "name": x["name"],
#         "total": x["price"] * x["quantity"]
#     },
#     filtered
# ))

# for product in result:
#     print(product["name"], "Total:", product["total"])

# # 25. სტუდენტების სრული ანალიზი
# # names = ["Luka", "Nika", "Saba", "Giorgi", "Ana"]
# # math_grades = [90, 65, 80, 45, 95]
# # python_grades = [85, 75, 90, 55, 100]
# # დავალება:

# # 1) zip()-ით გააერთიანეთ სამივე სია.
# # 2) გამოთვალეთ თითოეული სტუდენტის საშუალო ქულა.
# # 3) filter()-ით დატოვეთ მხოლოდ ის სტუდენტები, რომელთა საშუალო ქულაც 70-ზე მეტია.
# # 4) map()-ით შექმენით ახალი სია შემდეგი ფორმატით:
# # Luka - Average: 87.5
# # Nika - Average: 70.0
# # Saba - Average: 85.0
# # Ana - Average: 97.5
# # 5) გამოიტანეთ საბოლოო სია.
# # message.txt
# # 13 KB

# names = ["Luka", "Nika", "Saba", "Giorgi", "Ana"]

# math_grades = [90, 65, 80, 45, 95]
# python_grades = [85, 75, 90, 55, 100]


# students = list(zip(names, math_grades, python_grades))


# averages = list(map(
#     lambda student: (
#         student[0],
#         (student[1] + student[2]) / 2
#     ),
#     students
# ))


# filtered = list(filter(lambda student: student[1] >= 70, averages))


# result = list(map(
#     lambda student: f"{student[0]} - Average: {student[1]}",
#     filtered
# ))

# for student in result:
#     print(student)

