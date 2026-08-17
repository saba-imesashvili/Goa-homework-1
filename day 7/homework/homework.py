# 1) განმარტებები:
# list (სია) - მონაცემთა სტრუქტურა, სადაც შეგვიძლია მრავალი ელემენტის თანმიმდევრულად შენახვა.
# .append(element) - მეთოდი, რომელსაც სიის ბოლოში გადაცემული ელემენტი ავტომატურად ემატება.
# .remove(element) - მეთოდი, რომელიც სიიდან შლის პირველსავე შესაბამის ელემენტს.
# len(list) - ფუნქცია, რომელიც აბრუნებს სიაში არსებული ელემენტების საერთო რაოდენობას.

# 2) 5 რიცხვის დამატება სიაში
print("\n--- Level 07: Task 2 ---")
my_list = []
for _ in range(5):
    my_list.append(int(input("Enter number for list: ")))
print(my_list)

# 3) ლუწები და კენტები ცალკე სიებში
evens = []
odds = []
for _ in range(10):
    num = int(input("Enter number (out of 10): "))
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)
print("Evens: evens, Odds: odds")

# 4) შერეული სია და წაშლა
mixed_list = [10, "apple", 3.14, True, "banana"]
print("Current list: mixed_list")
item_to_remove = input("Enter element to remove: ")

# ტექსტური input-ის კონვერტაცია სხვა ტიპებზე შემოწმებისთვის
found = False
for item in mixed_list:
    if str(item) == item_to_remove:
        mixed_list.remove(item)
        found = True
        break
if not found:
    print("Invalid Choice")
else:
    print("Updated list: mixed_list")

# 5) BONUS: პროდუქტების CLI

products = ["Milk", "Bread"]
print("[პროდუქტების სია]")
print("1. პროდუქტის დამატება.\n2. პროდუქტის წაშლა.\n3. პროდუქტების რაოდენობის გაგება.")
choice = input("აირჩიეთ მოქმედება (1-3): ")

if choice == '1':
    new_prod = input("შეიყვანეთ პროდუქტის სახელი: ")
    products.append(new_prod)
    print("დაემატა. სია: products")
elif choice == '2':
    rem_prod = input("შეიყვანეთ წასაშლელი პროდუქტი: ")
    if rem_prod in products:
        products.remove(rem_prod)
        print("წაიშალა. სია: products")
    else:
        print("Invalid Choice")
elif choice == '3':
    print("პროდუქტების რაოდენობა: {len(products)}")
else:
    print("Invalid Choice")