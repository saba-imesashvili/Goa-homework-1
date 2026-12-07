# # 1. კვადრატების სია
# # შექმენით List Comprehension, რომელიც 1-დან 20-მდე რიცხვების კვადრატებს შეინახავს ახალ სიაში.

# squares = [x ** 2 for x in range(1, 21)]

# print(squares)
# # 2. ლუწი რიცხვები
# # შექმენით რიცხვების სია 1-დან 50-მდე და List Comprehension-ის დახმარებით შეინახეთ მხოლოდ ლუწი რიცხვები.
# # ვქმნით რიცხვების სიას 1-დან 50-მდე
# numbers = list(range(1, 51))


# even_numbers = [x for x in numbers if x % 2 == 0]


# print(even_numbers)
# # 3. კენტი რიცხვების კვადრატები
# # შექმენით List Comprehension, რომელიც 1-დან 30-მდე მხოლოდ კენტი რიცხვების კვადრატებს შეინახავს.

# odd_squares = [x ** 2 for x in range(1, 31) if x % 2 != 0]


# print(odd_squares)
# 4. რიცხვების გაორმაგება
# შექმენით სია 1-დან 15-მდე და List Comprehension-ის გამოყენებით თითოეული რიცხვი გაამრავლეთ 2-ზე.

# numbers = list(range(1, 16))


# doubled = [x * 2 for x in numbers]


# print(doubled)
# 5. 3-ზე გაყოფადი რიცხვები
# List Comprehension-ის დახმარებით შექმენით სია, რომელშიც იქნება 1-დან 100-მდე მხოლოდ ის რიცხვები, რომლებიც 3-ზე იყოფა უნაშთოდ.

# divisible_by_3 = [x for x in range(1, 101) if x % 3 == 0]

# print(divisible_by_3)
# # 6. შემთხვევითი რიცხვები
# # random მოდულის გამოყენებით შექმენით სია, რომელშიც იქნება 10 შემთხვევითი რიცხვი 1-დან 100-მდე.

# import random

# random_numbers = [random.randint(1, 100) for x in range(10)]

# print(random_numbers)
# # 7. შემთხვევითი ლუწი რიცხვები
# # random მოდულის გამოყენებით 15-ჯერ დააგენერირეთ შემთხვევითი რიცხვები 1-დან 50-მდე და შეინახეთ მხოლოდ ლუწი რიცხვები.

# import random

# random_numbers = [random.randint(1, 50) for x in range(15)]

# even_numbers = [x for x in random_numbers if x % 2 == 0]

# print("ყველა რიცხვი:", random_numbers)

# print("ლუწი რიცხვები:", even_numbers)
# # 8. რიცხვების შემთხვევითი არჩევა
# # შექმენით სია 1-დან 20-მდე და random.randint() მეთოდის დახმარებით შემთხვევით აირჩიეთ ერთი რიცხვი.

# import random

# numbers = list(range(1, 21))

# random_number = random.randint(1, 20)

# print("სია:", numbers)

# print("შემთხვევითი რიცხვი:", random_number)
# # 9. კოდის მუშაობის დრო
# # time მოდულის გამოყენებით გაზომეთ, რამდენი დრო დასჭირდება Python-ს 1-დან 100000-მდე რიცხვების კვადრატების List Comprehension-ით შექმნას.
# import time

# start_time = time.time()

# squares = [x ** 2 for x in range(1, 100001)]

# end_time = time.time()

# execution_time = end_time - start_time

# print("კოდის მუშაობის დრო:", execution_time, "წამი")
# # 10. გამოიცანი რიცხვი (Number Guessing Game)

# # შექმენით თამაში random მოდულის გამოყენებით.
# # - კომპიუტერმა შემთხვევით უნდა აირჩიოს ერთი რიცხვი 1-დან 10-მდე.
# # - მომხმარებელმა input()-ის დახმარებით უნდა შეიყვანოს თავისი ვარაუდი.
# # - თუ მომხმარებლის შეყვანილი რიცხვი დაემთხვევა კომპიუტერის მიერ არჩეულ რიცხვს, დაბეჭდეთ: "გილოცავ! შენ გამოიცანი რიცხვი!"
# # - თუ ვერ გამოიცნობს, დაბეჭდეთ: "სამწუხაროდ, ვერ გამოიცანი!"
# # - ბოლოს გამოიტანეთ კომპიუტერის მიერ არჩეული სწორი რიცხვი.


# import random


# computer_number = random.randint(1, 10)


# user_number = int(input("აირჩიე რიცხვი 1-დან 10-მდე: "))


# if user_number == computer_number:


#     print(" შენ გამოიცანი რიცხვი!")

# else:

#     print("სამწუხაროდ, ვერ გამოიცანი!")

# print("სწორი რიცხვი იყო:", computer_number)