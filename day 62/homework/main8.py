import operations

a = float(input("შეიყვანე პირველი რიცხვი: "))
b = float(input("შეიყვანე მეორე რიცხვი: "))

operation = input("აირჩიე ოპერაცია (divide ან power): ")

if operation == "divide":
    if b != 0:
        print("შედეგი:", operations.divide(a, b))
    else:
        print("ნულზე გაყოფა არ შეიძლება!")

elif operation == "power":
    print("შედეგი:", operations.power(a, b))

else:
    print("არასწორი ოპერაცია!")