# 1) while loop (ხოლო ციკლი) გამოიყენება კოდის ბლოკის მრავალჯერ გასამეორებლად მანამ, სანამ
# მოცემული პირობა არის ჭეშმარიტი (True). სინტაქსი: while პირობა: კოდი.
# მნიშვნელოვანია ციკლის შიგნით იცვლებოდეს პირობის ცვლადი, რათა არ მივიღოთ უსასრულო ციკლი (infinite loop).

# 2) 1-დან მომხმარებლის რიცხვამდე while-ით
print("\n--- Level 10: Task 2 ---")
w_limit = int(input("Enter number for while loop: "))
counter = 1
while counter <= w_limit:
    print(counter, end=" ")
    counter += 1
print()

# 3) ლუწ-კენტობის ჩვენება while-ით
counter = 1
while counter <= w_limit:
    if counter % 2 == 0:
        print(f"{counter} this number is even.")
    else:
        print(f"{counter} this number is odd.")
    counter += 1

# 4) HTML თეგების განმარტება:
# <thead> - აჯგუფებს ცხრილის სათაურის კონტენტს (header row).
# <tbody> - აჯგუფებს ცხრილის ძირითად შიგთავსს/მონაცემებს.
# <tfoot> - აჯგუფებს ცხრილის შეჯამების/ფუტერის ნაწილს (მაგ. ჯამები).

# 5) BONUS: რეგისტრაციის და ავტორიზაციის CLI
print("\n--- Level 10: BONUS Authentication system ---")
registered_user = {}

while True:
    print("\n1. Registration\n2. Login\n3. Stop Programm")
    choice = input("Choose option: ")
    
    if choice == '1':
        # რეგისტრაციის ლოგიკა
        uname = input("Enter username: ")
        email = input("Enter email: ")
        password = input("Enter password: ")
        registered_user = {"username": uname, "email": email, "password": password}
        print("Registration successfully!")
    elif choice == '2':
        # ავტორიზაციის ლოგიკა
        log_email = input("Enter your email: ")
        log_pass = input("Enter your password: ")
        if registered_user and registered_user.get("email") == log_email and registered_user.get("password") == log_pass:
            print("Login successfully!")
            break
        else:
            print("Incorrect email or password!")
    elif choice == '3':
        print("Stopping program...")
        break
    else:
        print("Invalid choice, choose 1, 2 or 3.")