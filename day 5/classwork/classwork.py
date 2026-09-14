# 1) მომხმარებელს შემოაყვანინეთ რიცხვი და შეამოწმეთ დადებითია თუ უარყოფითი.
number = int(input("enter your number: "))
if number >= 0:
    print("Positive")
elif number < 0:
    print("Negative")


# 2)მომხარებელს შემოაყვანინეთ ასაკი და შეამოწმეთ სრულწლოვანი არის თუ არა .

age = int(input("enter your age: "))

if age >= 18:
    print("zrdasuli")
else: 
    print("false")

# 3)მომხმარებლს შემოაყვანინეთ რიცხვი და თუ 10 ზე მეტია შედეგად გაამრავლეთ 2 ზე.

number = int(input("enter your number: "))
if number > 10:
    print(number * 2)
else: 
    print(number)

# 4)მომხმარებელს შემოაყვანინეთ თავისი მიღებული ქულა, მაგ: თუ ქულა არის 90ზე მეტი ამ შემთხვევაში მან  მიიღო A თუ არის 80ზე მეტი და 90-ზე ნაკლები ამ შემთხვევაში მან მიიღო B თუ ქულა არის 80ზე ნაკლები და 70ზე მეტი ამ შემთხვევაში C ხოლო თუ 70 ზე ნაკლები მიიღო მაშინ C-
grade = int(input("enter your grade"))

if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
else:
    print("C-")
