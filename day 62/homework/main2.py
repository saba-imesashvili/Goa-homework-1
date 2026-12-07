import numbers

number = int(input("შეიყვანე რიცხვი: "))

if numbers.is_even(number):
    print("ლუწია")
else:
    print("კენტია")

if numbers.is_positive(number):
    print("დადებითია")
else:
    print("უარყოფითია ან ნულია")