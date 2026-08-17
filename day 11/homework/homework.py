# 1) საიდუმლო რიცხვის გამოცნობა
secret = 7
num = 0
while num != secret:
    num = int(input("Guess the secret number: "))
print("you win")

# 2) სიის შევსება 1-დან 20-მდე while ციკლით
a_val, b_val = 1, 20
nums_while = []
while a_val <= b_val:
    nums_while.append(a_val)
    a_val += 1
print(f"Filled list using while: {nums_while}")

# 3) სრულწლოვანების შემოწმება
age_check = 0
while age_check < 18:
    age_check = int(input("Enter your age for adulthood verification: "))
print("თქვენ სრულწლოვანი ხართ")

# 4) მხოლოდ ლუწები 1-20 (while)
i = 1
while i <= 20:
    if i % 2 == 0:
        print(i, end=" ")
    i += 1
print()

# 5) მხოლოდ კენტები 1-20 (while)
i = 1
while i <= 20:
    if i % 2 != 0:
        print(i, end=" ")
    i += 1
print()

# 6) Flowchart (ბლოკ-სქემა) არის ალგორითმის ან პროცესის გრაფიკული/ვიზუალური გამოსახულება
# სხვადასხვა გეომეტრიული ფიგურების (მართკუთხედი, რომბი) და ისრების გამოყენებით.
# 7) კონცეფციები:
# Sequence (თანმიმდევრობა) - კოდის ხაზების შესრულება ზემოდან ქვემოთ, რიგრიგობით.
# Selection (არჩევანი) - კოდის განშტოება პირობების მიხედვით (if-else).
# Iteration (იტერაცია/ციკლი) - კოდის გარკვეული ნაწილის განმეორებითი შესრულება (for, while).