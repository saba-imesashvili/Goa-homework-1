# 1. *მრავალი არგუმენტის პროდუქტი (args): დაწერე ფუნქცია calculate_product(*args), რომელიც მიიღებს ნებისმიერი რაოდენობის რიცხვებს და დააბრუნებს მათი ნამრავლის შედეგს.
# def calculate_product(*args):
#     result = 1

#     for num in args:
#         result += num

#     return result

# print(calculate_product(2, 3, 4, 5))

# 2. ავტომობილის კონფიგურაცია (kwargs): დაწერე ფუნქცია configure_car(**kwargs), რომელიც იღებს ავტომობილის მახასიათებლებს (მაგ: ბრენდი, მოდელი, წელი, ფერი) და ბეჭდავს თითოეულ მათგანს ფორმატით: [მახასიათებელი] -> [მნიშვნელობა].
# def configure_car(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key} -> {value}")

# configure_car(brand="Bmw", model="M5", year=2024, color="blue")

# 3. პაროლის გენერატორი (random): დაწერე პროგრამა, რომელიც random მოდულის გამოყენებით აგენერირებს შემთხვევით 4-ნიშნა ციფრულ კოდს (პინ-კოდს) და უჩვენებს მომხმარებელს.
# import random

# password = random.randint(1000, 9999)

# print(password)

# 4. ტაიმერი / ათვლა (time): დაწერე პროგრამა, რომელიც იწყებს ათვლას 5-დან 1-მდე (5, 4, 3, 2, 1), თითოეულ ნაბიჯს შორის აკეთებს 1-წამიან შეყოვნებას (time.sleep) და ბოლოს ბეჭდავს ტექსტს: "დრო ამოიწურა!".
# import time

# for i in range(5, 0, -1):
#     print(i)
#     time.sleep(1)

# print("დრო ამოიწურა")

# 5. კენტი რიცხვების გაფილტრვა (List Comprehension): შექმენი 1-დან 40-მდე რიცხვების სია და List Comprehension-ის გამოყენებით გამოიტანე მხოლოდ კენტი რიცხვები.
# numbers = [x for x in range(1, 41) if x % 2 != 0]

# print(numbers)

# 6. კუბების გენერაცია (List Comprehension): შექმენი 1-დან 12-მდე რიცხვების კუბების (x^3) სია.
# cubes = [x ** 3 for x in range(1, 13)]

# print(cubes)

# 7. ასოებით ფილტრაცია ("მ"-ზე დაწყებული): გაქვს სიტყვების სია: ["მანქანა", "ვაშლი", "მზე", "სახლი", "მდინარე"]. List Comprehension-ით შექმენი ახალი სია, სადაც შევა მხოლოდ "მ" ასოზე დაწყებული სიტყვები.
# words = ["მანქანა", "ვაშლი", "მზე", "სახლი", "მდინარე"]

# new_words = [word for word in words if word.startswith("მ")]

# print(new_words)

# 8. უარყოფითი რიცხვების ნულებით ჩანაცვლება: მოცემულია სია: [-3, 5, -1, 0, 8, -10, 4]. თუ რიცხვი უარყოფითია, ჩაწერე ნული (0), წინააღმდეგ შემთხვევაში დატოვე თავისივე თავი. 
# numbers =  [-3, 5, -1, 0, 8, -10, 4]

# new_numbers = [0 if x < 0 else x for x in numbers]

# print(new_numbers)

# 9. სიტყვების სიგრძის გამოთვლა: მოცემულია პროგრამირების ენების სია: ["python", "javascript", "html", "css", "c++"]. შექმენი სია, რომელიც შეინახავს თითოეული ენის დასახელების სიმბოლოების რაოდენობას (len).
# languages = ["python", "javascript", "html", "css", "c++"]

# lengths = [len(x) for x in languages]

# print(lengths)

# 10. 11-ის ჯერადი რიცხვები: აიღე დიაპაზონი 1-დან 100-მდე და შექმენი სია მხოლოდ იმ რიცხვებით, რომლებიც უმთლესად იყოფა 11-ზე.
# numbers = [x for x in range(1, 101) if x % 11 == 0]

# print(numbers)

# 11. ტექსტის ტრანსფორმაცია (დიდი ასოები): გაქვს სია: ["frontend", "backend", "fullstack", "database"]. List Comprehension-ით გადაიყვანე ყველა სიტყვა სრულად დიდ ასოებში.
# words = ["frontend", "backend", "fullstack", "database"]

# new_words = [x.upper() for x in words]

# print(new_words)

# 12. ორი პირობა ერთდროულად: 1-დან 50-მდე დიაპაზონში შექმენი სია იმ რიცხვებისთვის, რომლებიც იყოფა 2-ზე, მაგრამ არ იყოფა 4-ზე.
# numbers = [x for x in range(1, 51) if x % 2 == 0 and x % 4 != 0]

# print(numbers)
# 13. პირობითი ტექსტური მარკირება: 1-დან 15-მდე რიცხვების სიისთვის შექმენი ახალი სია, სადაც ლუწი რიცხვების ნაცვლად ჩაიწერება "Even", ხოლო კენტების ნაცვლად — "Odd".
# numbers = [x for x in range(1, 16)]

# new_numbers = ["Even" if x % 2 == 0 else "Odd" for x in numbers]

# print(new_numbers)

# 14. მატრიცის ელემენტების ამოღება (Flatten 2D List): გაქვს ორგანზომილებიანი სია: [[10, 20], [30, 40], [50, 60]]. List Comprehension-ის გამოყენებით გარდაქმენი ის ერთგანზომილებიან ბრტყელ სიად.
# matrix = [[10, 20], [30, 40], [50, 60]]

# flat_list = [x for row in matrix for x in row]

# print(flat_list)
