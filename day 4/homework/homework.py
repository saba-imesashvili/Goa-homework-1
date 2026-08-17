# 1) შეცდომების გასწორება და ახსნა:
# შეცდომები ორიგინალ კოდში:
# name = "Saba  -> აკლდა დამხურავი ბრჭყალი (SyntaxError)
# age != '16' -> არასწორი მინიჭება, != არის შედარების ოპერატორი (SyntaxError)
# number2 -> '10' -> ისარი -> არ არის ვალიდური სინტაქსი (SyntaxError)
# print(NUMBER1 + NUMBER2 -> Python მგრძნობიარეა რეგისტრის მიმართ (Case-sensitive), ცვლადები პატარა ასოებით იყო და არა დიდით. ასევე აკლდა ფრჩხილი.

# გასწორებული კოდი:
name = "Saba"
age = '16'
number1 = 10
number2 = '10'

print(name)
print(age)
print(number1 + int(number2)) # გადავიყვანეთ ინტეგერში შესაკრებად

# 2) მეორე კოდის გასწორება:
# ორიგინალში აკლდა ფრჩხილები და ბრჭყალები input-ის სინტაქსში. NUMBER1 და NUMBER2 ეწერა დიდით.
number1 = int(input("Please enter first number: "))
number2 = int(input("Please enter second number: "))
print(number1 + number2)

# 3) 5 ცვლადი და ყველა ოპერაცია
print("\n--- Level 04: Task 3 ---")
a, b, c, d, e = 10, 5, 2, 4, 1
print(f"Sum: {a + b + c + d + e}")
print(f"Sub: {a - b - c - d - e}")
print(f"Mul: {a * b * c * d * e}")
print(f"Div: {a / b / c / d / e}")

# 4) ფორმატირებული გამოტანა და გამრავლება 2-ზე
print("\n--- Level 04: Task 4 ---")
user_name = input("Enter name: ")
user_last = input("Enter last name: ")
user_age = input("Enter age: ")
user_color = input("Enter favorite color: ")
fav_num = int(input("Enter favorite number: "))
user_city = input("Enter city: ")

print(f"name: {user_name}\nlast name: {user_last}\nage: {user_age}")
print(f"favorite color: {user_color}\nfavorite number: {fav_num}\nciry: {user_city}")
print(f"{fav_num} * 2 = {fav_num * 2}")

