import shop

price = float(input("შეიყვანე პროდუქტის ფასი: "))
quantity = int(input("შეიყვანე რაოდენობა: "))
discount = float(input("შეიყვანე ფასდაკლება (%): "))

total = shop.calculate_total(price, quantity)

final_price = shop.apply_discount(total, discount)

print("საბოლოო თანხა:", final_price)