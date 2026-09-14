# 1
def avg_numbers(*args):
    if not args:
        return 0 

    total = 0

    for number in args:
        total += number

    return total / len(args)


print(avg_numbers(10, 20, 30,))
print(avg_numbers())

#2
def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# 3

with open("images.png", "rb") as source:
    data = source.read()

with open("images.png", "wb") as destination:
    destination.write(data)

# 4
def iff(*args, **kwargs):
    if type(args) == tuple:
        print("args in tuple")
    elif type(kwargs) == tuple:
        print("kwargs is tuple")

iff(1, role="admin")
