# **1. კვირის დღეები — Match Case**
# შექმენით პროგრამა, რომელიც მომხმარებელს სთხოვს შეიყვანოს რიცხვი 1-დან 7-მდე. `match case`-ის გამოყენებით გამოიტანეთ შესაბამისი კვირის დღე.
# თუ მომხმარებელი შეიყვანს სხვა რიცხვს, გამოიტანეთ `"Invalid day"`.
# day = int(input("enter a number (1-7): "))

# match day:
#     case 1:
#         print("monday")
#     case 2:
#         print("tuesday")
#     case 3:
#         print("wednesday")
#     case 4:
#         print("thursday")
#     case 5:
#         print("friday")
#     case 6:
#         print("saturday")
#     case 7:
#         print("sunday")
#     case _:
#         print("invalid day")
# **2. კალკულატორი — Match Case + Function**
# შექმენით ფუნქცია სახელად `calculator()`.
# მომხმარებელს შემოაყვანინეთ ორი რიცხვი და მათემატიკური ოპერაცია (`+`, `-`, `*`, `/`).
# `match case`-ის გამოყენებით შეასრულეთ შესაბამისი მოქმედება. თუ ოპერაცია არასწორია, გამოიტანეთ `"Invalid operation"`.
# def calculator():
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     operation = input("Enter operation (+, -, *, /): ")

#     match operation:
#         case "+":
#             print(num1 + num2)
#         case "-":
#             print(num1 - num2)
#         case "*":
#             print(num1 * num2)
#         case "/":
#             if num2 != 0:
#                 print(num1 / num2)
#             else:
#                 print("Cannot divide by zero")
#         case _:
#             print("Invalid operation")


# calculator()
# \**3. რიცხვების ჯამი — *args**
# შექმენით ფუნქცია `calculate_sum(*args)`, რომელსაც გადაეცემა რამდენიმე რიცხვი.
# ფუნქციამ უნდა გამოიტანოს გადაცემული ყველა რიცხვის ჯამი.
# მაგალითად:
# `calculate_sum(10, 20, 30, 40)`
# def calculate_sum(*args):
#     print(sum(args))


# calculate_sum(10, 20, 30, 40)
# **4. ხილის სია — Match Case**
# შექმენით სია:
# `fruits = ["Apple", "Banana", "Orange"]`
# მომხმარებელს შემოაყვანინეთ ერთ-ერთი მოქმედება: `show`, `add` ან `exit`.
# - `show` — გამოიტანეთ მთელი სია.
# - `add` — მომხმარებელს შემოაყვანინეთ ახალი ხილი, დაამატეთ სიაში და გამოიტანეთ განახლებული სია.
# - `exit` — გამოიტანეთ `"Goodbye!"`.
# - სხვა შემთხვევაში — `"Invalid choice"`.
# fruits = ["Apple", "Banana", "Orange"]

# choice = input("Enter choice (show, add, exit): ")

# match choice:
#     case "show":
#         print(fruits)

#     case "add":
#         fruit = input("Enter new fruit: ")
#         fruits.append(fruit)
#         print(fruits)

#     case "exit":
#         print("Goodbye!")

#     case _:
#         print("Invalid choice")
# \**5. რიცხვების ოპერაციები — Function + *args + Match Case**
# შექმენით ფუნქცია `number_operations(*args)`.
# ფუნქციის შიგნით მომხმარებელს შემოაყვანინეთ მოქმედება: `sum`, `max` ან `min`.
# - `sum` — გამოიტანეთ ყველა რიცხვის ჯამი.
# - `max` — გამოიტანეთ ყველაზე დიდი რიცხვი.
# - `min` — გამოიტანეთ ყველაზე პატარა რიცხვი.
# - სხვა შემთხვევაში — `"Invalid choice"`.
# def number_operations(*args):
#     operation = input("Enter operation (sum, max, min): ")

#     match operation:
#         case "sum":
#             print(sum(args))

#         case "max":
#             print(max(args))

#         case "min":
#             print(min(args))

#         case _:
#             print("Invalid choice")


# number_operations(10, 20, 30, 40, 50)
# \**6. ლუწი და კენტი რიცხვები — Function + *args**
# შექმენით ფუნქცია `check_numbers(*args)`, რომელსაც გადაეცემა რამდენიმე რიცხვი.
# გამოიყენეთ `for` ციკლი და გამოიტანეთ ცალ-ცალკე ყველა ლუწი და კენტი რიცხვი.
# def check_numbers(*args):
#      even = []
#      odd = []

#      for num in args:
#         if num % 2 == 0:
#             even.append(num)
#         else:
#             odd.append(num)

#         print("Even numbers:", even)
#         print("Odd numbers:", odd)


# check_numbers(1, 2, 3, 4, 5, 6, 7, 8)
# **7. სტუდენტის შეფასება — Match Case + Function**
# შექმენით ფუნქცია `check_grade()`.
# მომხმარებელს შემოაყვანინეთ ქულა 0-დან 100-მდე.
# `match case`-ის გამოყენებით შეამოწმეთ ქულა:
# - 90-100 — `"Excellent"`
# - 70-89 — `"Good"`
# - 50-69 — `"Average"`
# - 0-49 — `"Failed"`
# - სხვა შემთხვევაში — `"Invalid grade"`.
# def check_grade():
#     grade = int(input("Enter grade (0-100): "))

#     match grade:
#         case grade if 90 <= grade <= 100:
#             print("Excellent")

#         case grade if 70 <= grade <= 89:
#             print("Good")

#         case grade if 50 <= grade <= 69:
#             print("Average")

#         case grade if 0 <= grade <= 49:
#             print("Failed")

#         case _:
#             print("Invalid grade")


# check_grade()
# \**8. სახელების მართვა — Function + *args + Match Case**
# შექმენით ფუნქცია `manage_names(*args)`.
# ფუნქციას გადაეცით რამდენიმე სახელი.
# მომხმარებელს შემოაყვანინეთ მოქმედება:
# - `show` — გამოიტანეთ ყველა სახელი.
# - `count` — გამოიტანეთ სახელების რაოდენობა.
# - `first` — გამოიტანეთ პირველი სახელი.
# - `last` — გამოიტანეთ ბოლო სახელი.
# - სხვა შემთხვევაში — `"Invalid choice"`.
# def manage_names(*args):
#     choice = input("Enter choice (show, count, first, last): ")

#     match choice:
#         case "show":
#             print(args)

#         case "count":
#             print(len(args))

#         case "first":
#             print(args[0])

#         case "last":
#             print(args[-1])

#         case _:
#             print("Invalid choice")


# manage_names("Saba", "Giorgi", "Nika", "Luka")
# \**9. პროდუქტების ფასები — Function + *args**
# შექმენით ფუნქცია `calculate_prices(*args)`, რომელსაც გადაეცემა რამდენიმე პროდუქტის ფასი.
# ფუნქციამ უნდა გამოიტანოს:
# - ყველა პროდუქტის ჯამური ფასი.
# - ყველაზე ძვირი პროდუქტის ფასი.
# - ყველაზე იაფი პროდუქტის ფასი.
# - ფასების საშუალო არითმეტიკული.
# def calculate_prices(*args):
#     print("Total price:", sum(args))
#     print("Most expensive:", max(args))
#     print("Cheapest:", min(args))
#     print("Average:", sum(args) / len(args))


# calculate_prices(10, 20, 30, 40, 50)
# **10. Mini Management System — ყველა გავლილი თემა**
# შექმენით ფუნქცია `manage_numbers(*args)`.
# ფუნქციას გადაეცით რამდენიმე რიცხვი.
# მომხმარებელს შემოაყვანინეთ მოქმედება:
# - `sum` — გამოიტანეთ ყველა რიცხვის ჯამი.
# - `max` — გამოიტანეთ ყველაზე დიდი რიცხვი.
# - `min` — გამოიტანეთ ყველაზე პატარა რიცხვი.
# - `even` — გამოიტანეთ მხოლოდ ლუწი რიცხვები.
# - `odd` — გამოიტანეთ მხოლოდ კენტი რიცხვები.
# - `average` — გამოიტანეთ საშუალო არითმეტიკული.
# - `reverse` — გამოიტანეთ რიცხვები შებრუნებული თანმიმდევრობით.
# - სხვა შემთხვევაში — `"Invalid command"`.

# def manage_numbers(*args):
#     command = input
#     "Enter command (sum, max, min, even, odd, average, reverse): "

# match command:
#  case "sum":
#             print(sum(args))

#         case "max":
#             print(max(args))

#         case "min":
#             print(min(args))

#         case "even":
#             for num in args:
#                 if num % 2 == 0:
#                     print(num)

#         case "odd":
#             for num in args:
#                 if num % 2 != 0:
#                     print(num)

#         case "average":
#             print(sum(args) / len(args))

#         case "reverse":
#             print(args[::-1])

#         case _:
#             print("Invalid command")


#  manage_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)