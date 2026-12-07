# 3. დაწერე პროგრამა, რომელიც სთხოვს მომხმარებელს შეიყვანოს ორი რიცხვი და გაჰყოფს ერთმანეთზე. გამოიყენე try except, რომ აირიდო ნულზე გაყოფის შეცდომა (ZeroDivisionError) და არასწორი სიმბოლოს შეყვანის შეცდომა (ValueError).

try:
    num1 = float(input("შეიყვანე პირველი რიცხვი: "))
    num2 = float(input("შეიყვანე მეორე რიცხვი: "))

    result = num1 / num2
    print(result)

except ZeroDivisionError:
    print("ნულზე გაყოფა არ მოსულა!")

except ValueError:
    print("შეიყვანოთ სწორი რიცხვი!")