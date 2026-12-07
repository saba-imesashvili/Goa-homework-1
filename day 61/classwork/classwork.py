# 1. შექმენით პროგრამა რომელიც მომხარებელს სთხოვს შეიყვანოს რიცხვი 1 დან 10 ამდე, match case ის დახმარებით გამოიტანეთ შესაბამისი კვირის დღე 
# 1 - monday
# 2- Tuesday
# 3 ..
# ...
# თუ მომხარებელი შეიყვანს სხვა რიცხვს გამოიტანეთ "invalid day"
day = int(input("enter a number (1-7): "))

match day:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7:
        print("sunday")
    case _:
        print("invalid day")
# 2. ახსენით რატო გვჭირდება Case _: და რა დროის მუშაობს იგი?, რა იწერება Match ში?, რას აკეთებს Case?, როდესაც ბევრი ინფორმაცია გვაქვს შესამოწმებელი რომელი ჯობია if else თუ Match Case და რატომ? 
# case _: — გამოიყენება ყველა იმ შემთხვევისთვის, რომელსაც ზემოთ მოცემული case-ები ვერ დაემთხვა. იგივეა, რაც else.
# case _ მუშაობს მხოლოდ მაშინ, როდესაც არცერთი სხვა case არ დაემთხვა.
# match-ში იწერება ცვლადი ან მნიშვნელობა, რომლის შემოწმებაც გვინდა.
# case ამოწმებს, ემთხვევა თუ არა მნიშვნელობა კონკრეტულ შემთხვევას.
# ბევრი კონკრეტული ვარიანტის შესამოწმებლად match case ხშირად უფრო მარტივი და წაკითხვადია, ხოლო რთული პირობებისთვის if-else უფრო მოქნილია
# 3. მომხარებელი შემოაყვანინეთ ორი რიცხვი და მათემატიკური ოპერაცია (+, -, *, /) match case ის გამოყენებით შეასრულეთ შესაბამისი მოქმედება.
# მაგ: 
#     Enter first Number: 10
#     Enter Second Number: 6
#     Enter operation: *

#     Result: 60
# თუ მომხმარებელი არასწორ ოპერაციას შეიყვანს გამოიტანეთ "Invalid operation"
num1 = int(input("Enter first Number: "))
num2 = int(input("Enter Second Number: "))
operation = input("Enter operation: ")

match operation:
    case "+":
        print("Result:", num1 + num2)
    case "-":
        print("Result:", num1 - num2)
    case "*":
        print("Result:", num1 * num2)
    case "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid operation")

# 4. შექმენით ხილის სია fruits = ["Apple", "Banana", "Orange"]
# მომხარებელს შემოაყვანინეთ ან show ან add ან exit და match case ის გამოიყენებით 
# თუ შეიყვანს:
#     show - გამოიტანე მთელი სია,
#     add - დაამატე ახალი ხილი და გამოიტანე ახალი ხილის სია ,
#     exit - გამოიტანე "Goodbye :("
fruits = ["Apple", "Banana", "Orange"]

choice = input("Enter show, add or exit: ")

match choice:
    case "show":
        print(fruits)
    case "add":
        new_fruit = input("Enter a fruit: ")
        fruits.append(new_fruit)
        print(fruits)
    case "exit":
        print("Goodbye ")
    case _:
        print("Invalid choice")


# 5. შექმენით ფუნქცია სახელად number_opertion, რომელის შიგნით შეიქმენბა რიცხვების სია [10,20,30,40]
# მომხმარებელი სთხოვეთ შემოიყვანონ sum,max ან min
# match case ის გამოყენებით:
#     sum - გამოიტანს ყველა რიცხვის ჯამს
#     max - გამოიტანს ყველაზე დიდ რიცხვს 
#     min - გამოიტანს ყველაზე პატარა რიცხვს 
#     სხვა შემთხვევაში დაბეჭდეთ "Invalid Choise"

def number_operation():
    numbers = [10, 20, 30, 40]

    choice = input("Enter sum, max or min: ")

    match choice:
        case "sum":
            print(sum(numbers))
        case "max":
            print(max(numbers))
        case "min":
            print(min(numbers))
        case _:
            print("Invalid Choice")

number_operation()

