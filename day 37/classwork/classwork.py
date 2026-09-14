# Level 37

# დავალება 1 (ლექსიკონის შექმნა): შექმენით ლექსიკონი student, სადაც გასაღებები იქნება "name", "age" და "subject", ხოლო მნიშვნელობები — შესაბამისი მონაცემები. დაბეჭდეთ მხოლოდ სტუდენტის სახელი და საგანი.
student = {
    "name" : 15,
    "age": 15,
    "subject": "python"
}

print(student["name"])
print(student["subject"])
# დავალება 2 (მნიშვნელობის შეცვლა და წაშლა): შექმენით ლექსიკონი პროდუქტის დასახელებითა და ფასით ({"apple": 2, "banana": 3}). განაახლეთ ბანანის ფასი 4-ით, დაამატეთ ახალი ელემენტი "orange": 5 და წაშალეთ "apple" del ოპერატორის გამოყენებით
product = {
    "apple": 2,
    "banana": 3,
}

product["banana"] = 4
product["orange"] = 5

del product["apple"]

print(product)
# დავალება 3 (dict.fromkeys): სიაში მოცემულია მოსწავლეების ID-ები: [101, 102, 103]. dict.fromkeys() მეთოდის გამოყენებით შექმენით ლექსიკონი, სადაც თითოეული ID-ის საწყისი მნიშვნელობა იქნება "absent".
id = [101, 102, 103]

student = dict.fromkeys(id, "absent")

print(student)