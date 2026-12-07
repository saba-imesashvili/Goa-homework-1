# # 1. wb / rb რეჟიმები

# # wb - ბინარულ ფაილში ჩაწერა

# data = b"Hello World"

# file = open("text.txt", "wb")
# file.write(data)
# file.close()

# # rb - ბინარული ფაილის წაკითხვა

# file = open("text.txt", "rb")
# data = file.read()
# print(data)
# file.close()

# # 2. *args და **kwargs

# # *args - რამდენიმე ჩვეულებრივი არგუმენტი

# def numbers(*args):
# print(args)

# numbers(10, 20, 30, 40)

# # **kwargs - key=value ტიპის არგუმენტები

# def user(**kwargs):
# print(kwargs)

# user(name="Saba", age=15, city="Tbilisi")

# # 3. join_wirds(*args)

# def join_wirds(*args):
# "-".join(args)
# return
# result = join_wirds("python", "javascript", "html")
# print(result)

# # 4. გასწორებული კოდი

# header = b"hello world"

# x = open("text.txt", "wb")
# x.write(header)
# x.close()

# # 5. register(**kwargs)

# def register(**kwargs):
# file = open("users.txt", "a")

# ```
# for key, value in kwargs.items():
#     file.write(f"{key}: {value}\n")

# file.write("----------------\n")
# file.close()
# ```

# username = input("შეიყვანე username: ")
# email = input("შეიყვანე email: ")
# password = input("შეიყვანე password: ")

# register(
# username=username,
# email=email,
# password=password
# )

# # 6. get_binary_file_size(filename)

# def get_binary_file_size(filename):
# file = open(filename, "rb")
# data = file.read()
# file.close()

# ```
# return len(data)
# ```

# print(get_binary_file_size("text.txt"))

# # 7. *args-დან ყველაზე პატარა და დიდი რიცხვის პოვნა

# # min() და max() არ გამოიყენება

# def find_min_max(*args):
# smallest = args[0]
# largest = args[0]

# for number in args:
#     if number < smallest:
#         smallest = number

#     if number > largest:
#         largest = number

# return smallest, largest


# small, big = find_min_max(10, 5, 20, 3, 15)

# print("ყველაზე პატარა:", small)
# print("ყველაზე დიდი:", big)
