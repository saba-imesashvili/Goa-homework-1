# დავალება 1
# List Comprehension-ის გამოყენებით შევქმნათ სია,
# რომელიც შეინახავს რიცხვებს 1-დან 10-ის ჩათვლით.

numbers = [i for i in range(1, 11)] 
print(numbers)


# დავალება 2
# შევქმნათ ახალი სია, სადაც თითოეული რიცხვი
# გამრავლებული იქნება 3-ზე.
numbers = [1,2,3,4,5,6,]
multiplied = [i * 3 for i in numbers]
print(multiplied)


# დავალება 3
# List Comprehension-ის დახმარებით შევქმნათ 50 რიცხვის სია.
# გამოვიტანოთ მხოლოდ ის რიცხვები, რომლებიც 5-ზე მეტია
# და 7-ზე უნაშთოდ იყოფა.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
result = [i for i in range(1, 51) if i > 5 and i % 7 == 0]
print(result)


# დავალება 4
# time მოდულის გამოყენებით გავზომოთ კოდის მუშაობის დრო.
# List Comprehension-ით დავბეჭდოთ რიცხვები 1-დან 10-ის ჩათვლით.

import time

start = time.time()

numbers = [i for i in range(1, 11)]
print(numbers)

end = time.time()

print("კოდის მუშაობის დრო:", end - start, "წამი")


# დავალება 5
# random მოდულის გამოყენებით შემთხვევითად
# გამოვიტანოთ რიცხვები 1-დან 50-ის ჩათვლით 5-ჯერ.

import random

for i in range(5):
    number = random.randint(1, 50)
    print(number)