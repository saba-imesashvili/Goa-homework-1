try:
    with open("file.txt"  "r",encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    with open("file.txt", "w") as file:
        file.write("ახალი ფაილი შიქმნ")
    print("ფაილი არარსებობდა და შეიქმნა")


# 2
person = {"name": "person1", "age": 29}

key = input("enter key:")

try:
    print(person[key])
except KeyError:
    print("არ არსებობს ასეთი გასაღები")



# 3

def safe_diivide():
    try:
        num1 = float(input("enter your num1"))
        num2 = float(input("enter your num2"))

        result = num1 / num2

    except ZeroDivisionError:
        print("არ შეიძლება ნულზე გაყოფა")
    except ValueError:
        print("numbers")
    else:
        print(result)


safe_diivide()