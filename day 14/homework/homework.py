# 1) ცარიელი სეტი და 5 ელემენტის დამატება
my_set = set()
my_set.add(1)
my_set.add(2)
my_set.add(3)
my_set.add(4)
my_set.add(5)
print(my_set)

# 2) ელემენტის დამატება და წაშლა სეტიდან
mixed_set = {1, 2, 3, 4, 5, 5, 5, 6, 7, "python"}
mixed_set.add("hello")
mixed_set.remove("python")
print(mixed_set)

# 3) სეტიდან ლუწების გადარჩევა სიაში
digits_set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_list_from_set = []
for item in digits_set:
    if item % 2 == 0:
        even_list_from_set.append(item)
print(even_list_from_set)

# 4) ცარიელ სეტში 1-დან 20-მდე ჩაყრა for-ით
set_1_20 = set()
for i in range(1, 21):
    set_1_20.add(i)

# 5) მხოლოდ კენტების ჩაყრა სეტში
odd_set = set()
for i in range(1, 21):
    if i % 2 != 0:
        odd_set.add(i)
print(f"Odd set: {odd_set}")

# 6) ორი სეტის გაერთიანება (union)
set_a = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
set_b = {"python", "hello", "world"}
combined_set = set_a.union(set_b)
print(combined_set)

# 7) მასივის (ლისტის) დამატება სეტში .update() მეთოდით
empty_set = set()
array_to_add = [100, 200, 300]
empty_set.update(array_to_add)
print(f"Set after update(): {empty_set}")