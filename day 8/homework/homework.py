# 1) 1-დან 20-მდე
for i in range(1, 21):
    print(i, end=" ")
print()

# 2) 1-დან მომხმარებლის რიცხვამდე
limit = int(input("Enter limit for loop: "))
for i in range(1, limit + 1):
    print(i, end=" ")
print()

# 3) 5 სახელი
names = ["Saba", "Anano", "Luka", "Nini", "Giorgi"]
for name in names:
    print(name)

# 4) 5 სიტყვის შემოტანა და დაბეჭდვა
words_list = []
for _ in range(5):
    words_list.append(input("Enter a word: "))
for w in words_list:
    print(w)

# 5) რიცხვების ჯამი სიიდან
numbers_list = [10, 20, 30, 40, 50]
total_sum = 0
for num in numbers_list:
    total_sum += num
print("Total sum: total_sum")

# 6) 5 რიცხვის შემოტანა, სიგრძის ჩვენება
num_input_list = []
for _ in range(5):
    num_input_list.append(int(input("Enter number: ")))
for n in num_input_list:
    print(n)
print("Length: {len(num_input_list)}")

# 7) ბანანის წაშლა და გამრავლების ტაბულა
fruits = ["apple", "banana", "orange", "kiwi"]
for f in fruits:
    if f == "banana":
        fruits.remove("banana")
for f in fruits:
    print(f)

# 8) გამრავლების ტაბულა
tab_num = int(input("Enter number for multiplication table: "))
for i in range(1, 11):
    print("tab_num * i = {tab_num * i}")

# 9) 10 რიცხვიდან მხოლოდ ლუწები
ten_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for n in ten_nums:
    if n % 2 == 0:
        print(n, end=" ")
print()

# 10) 5 სახელი ციკლით
five_names = []
for _ in range(5):
    five_names.append(input("Enter name: "))
for name in five_names:
    print(name)

# 11) მაქსიმალურის პოვნა ხელით for ციკლში
max_find_list = [4, 12, 85, 1, 45]
max_val = max_find_list[0]
for n in max_find_list:
    if n > max_val:
        max_val = n
print("Max value: max_val")

# 12) სიტყვის ასო-ასო დაბეჭდვა
spell_word = input("Enter a word to spell: ")
for letter in spell_word:
    print(letter)

# 13) ცხოველების სახელები დიდ ასოებში
animals = ["dog", "cat", "lion"]
for animal in animals:
    print(animal.upper())

# 14) მომხმარებლის მიერ განსაზღვრული სიგრძის სია
list_len = int(input("How many numbers do you want to add? "))
user_built_list = []
for _ in range(list_len):
    user_built_list.append(int(input("Enter num: ")))
for item in user_built_list:
    print(item)
print("Final dynamic list length: {len(user_built_list)}")

# 15) დადებითი და უარყოფითი რიცხვების დათვლა
pos_neg_list = [-5, 3, -1, 10, 0, -2]
pos_count = 0
neg_count = 0
for n in pos_neg_list:
    if n > 0:
        pos_count += 1
    elif n < 0:
        neg_count += 1
print("Positives: pos_count, Negatives: reg_count")