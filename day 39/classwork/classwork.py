# Level 37 
# ​დავალება 1 მეთოდები count() და index()
# ​მოცემულია სია:
# letters = ["a", "b", "c", "a", "b", "a", "d", "e"]
# ​1) count() მეთოდის გამოყენებით დაითვალეთ, რამდენჯერ გვხვდება ასო "a" სიაში.
letters = ["a", "b", "c", "a", "b", "a", "d", "e"]
a_count = letters.count("a")
print(a_count)

# ​2)index() მეთოდის გამოყენებით იპოვეთ პირველი "b" ასოს ინდექსი (პოზიცია).
b_index = letters.index("b")
print(b_index)

# ​დავალება 2: სორტირება (sorted)
# ​მოცემულია რიცხვების სია:
# scores = [45, 12, 89, 33, 67, 21]
# ​1) შექმენით ახალი სია sorted_scores, სადაც ელემენტები დალაგებული იქნება ზრდადობის მიხედვით და დაბეჭდეთ.
scores = [45, 12, 89, 33, 67, 21]

sorted_scores = sorted(scores)
print(sorted_scores)



# ​2)დაბეჭდეთ სია კლებადობის მიხედვით (reverse=True-ს გამოყენებით).
sorted_scores = sorted(scores)
print(sorted(scores, reverse=True))

# დავალება 3: ჩაშენებული ფუნქციები 
# ​მოცემულია კვირის ტემპერატურების სია:
# temperatures = [18, 22, 15, 25, 30, 21, 19]

# ​1) იპოვეთ და დაბეჭდეთ ყველაზე დაბალი (min) და ყველაზე მაღალი (max) ტემპერატურა.
# ​2)იპოვეთ ტემპერატურების ჯამი (sum).
# ​3. გამოითვალეთ საშუალო ტემპერატურა  და დაბეჭდეთ მიღებული შედეგი```

temperatures = [18, 22, 15, 25, 20]

temperatures = [18, 22, 15, 25, 20]

print(min(temperatures))
print(max(temperatures))


print(sum(temperatures))


average = sum(temperatures) / len(temperatures)
print(average)