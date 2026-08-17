# 1) შექმენი ცარიელი სეტი და დაამატე მასში 5 ელემენტი.
set1 = set()

set1.add(1)
set1.add(2)
set1.add(3)
set1.add(4)
set1.add(5)

print(set1)
# 2) შექმენი სეტი სადაც გექნება  {1,2,3,4,5,5,5,6,7,"python"} დაამატე მასში "hello" და ამოშალე "python".
set2 = {1,2,3,4,5,5,5,6,7,"python"}

set2.add("hello")
set2.remove("python")

print(set2)
# 3) შექმენი სეტი სადაც გექნება მოცემული რიცხვები 1-დან 10-მდე და შექმენი ცარიელი სია სადაც დაამატებ მხოლო ლუწ რიცხვებს სეტიდან.
set = {1,2,3,4,5,6,7,8,9,10}

even_numbers = []

for num in set:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)
# 4) შექმენი ცარიელი სეტი და for loop გამოყენებით დაამატე სეტში რიცხვები 1-დან 20-მდე.
set = {}

even_numbers = []

for num in set:
    if num % 2 ==0:
        even_numbers.append(num)

print(even_numbers)
# 5) შექმენი ცარიელი სეტი სადაც დაამატებ მხოლოდ კენტებს for loop გამოყენებით.


set = set()

for i in range(1, 21):
    if i % 2 != 0:
        set.add(i)

print(set)
# 6) შექმენით სეტი სადაც გექნებათ რიცხვები 1-დან 10-მდე და ასევე შექმენით მეორე სეტი სადაც გექნებათ  {"python","hello","world"} და გააერთიანე იგი ერთ სეტად.


set6 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
set7 = {"python", "hello", "world"}

result = set6.union(set7)

print(result)
# 7) შექმენი ცარიელი სეტი და ასევე შექმენი მასივი სადაც რა რაიმე რიცხვები გექნება და ეს მასივი დაამატე სეტში. 
# (მინიშნება: დაგჭირდებათ update - მოიძიეთ  ინფორმაცია).
# 7) შექმენი ცარიელი სეტი და სიიდან დაამატე ელემენტები update()-ის გამოყენებით.

set8 = set()

numbers = [10, 20, 30, 40, 50]

set8.update(numbers)

print(set8)