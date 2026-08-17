# 1) შექმენი tuple სადაც გექნება ჩასმული მანქნის ბრენდები და გამოიტანე პირველი და ბოლო ელემენტი.
# კორტეჟის (tuple) შექმნა მანქანის ბრენდებით
cars = ("Bmw", "Mercedes", "lambo", "Toyota", "Porsche")

print(cars[0])
print(cars[-1])

# 2) შექმენი ცარიელი სია და append გამოყენებით დაამატე 5 ელემენტი და შემდეგ მოაქცია სიაზე Type conversion (tuple-ზე შეცვალე) და გამოიტანე შედეგი.
# ცარიელი სიის შექმნა
my_list = []

my_list.append("ვაშლი")
my_list.append("ბანანი")
my_list.append("ატამი")
my_list.append("საზამთრო")
my_list.append("კივი")

my_tuple = tuple(my_list)

print(my_tuple)
# 3) შექმენი ცარიელი სეტი და add გამოყენებით დაამატე 3 რიცხვი და მერე გადააქციე tuple-ად და გამოიტანე იმ 
# tuple-დან გამოიტანე უდიდესი და უმცირესი რიცხვი და ასევე გამოიტანე მათი ჯამი.

my_set = set()


my_set.add(22)
my_set.add(12)
my_set.add(27)

numbers_tuple = tuple(my_set)

max_num = max(numbers_tuple)
min_num = min(numbers_tuple)
total_sum = sum(numbers_tuple)

print(max_num)
print(min_num)
print(total_sum)


# 4) შექმენი ცარიელი სეტი და დაამატე რიცხვები 1-დან 20-მდე for loop გამოყენებით და შემდეგ როცა ყველა რიცხვს დაამატებ set გადააქციე tuple-ად და გამოიტანე იგი.

numbers_set = set()


for i in range(1, 21):
    numbers_set.add(i)


tuple = tuple(numbers_set)

print(tuple)

# 5) Hard - შექმენი სია სადაც გექნება ეს ელემენტები [1,2,3,True,False,"hello","python"] და შექმენი 3 ცარიელი სია integer, bool, string და for loop გამოყენებით გაუყვები თავდაპირველ სიას და if statment-ით გადაანაწილებს ტიპებს თავის სიებში მაგ: თუ ელემენტი integer მაშინ დაამატებ სიაში რომელსაც ჰქვია integer და ბოლოს


list = [1, 2, 3, True, False, "hello", "python"]


integer_list = []
bool_list = []
string_list = []


for item in list:
    if type(item) == bool:
        bool_list.append(item)
    elif type(item) == int:
        integer_list.append(item) 
    elif type(item) == str:
        string_list.append(item)


integer_tuple = tuple(integer_list)
bool_tuple = tuple(bool_list)
string_tuple = tuple(string_list)


print("integer (tuple):", integer_tuple)
print("bool (tuple):", bool_tuple)
print("string (tuple):", string_tuple)

