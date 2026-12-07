# 1. ახსენი რას აკეთებს try, except, else, finally? დაწერე რაიმე კოდი რაშიც ყველა ამ ბლოკს გამოიყენებ.

# try — კოდი, სადაც შეცდომა შეიძლება მოხდეს.

# except — შეცდომის დამუშავება.

# else — სრულდება მაშინ, როცა try შეცდომის გარეშე შესრულდა.

# finally — სრულდება ყოველთვის, შეცდომა იქნება თუ არა.

# 2. დაწერე ფუნქცია get_char(text, position), სადაც try ბლოკში დააბრუნებ ტექსტიდან მითითებულ პოზიციაზე არსებულ ასოს, except IndexError ბლოკში დაიჭერ შეცდომას (თუ ინდექსი ტექსტის სიგრძეს აღემატება) და დაბეჭდავ "ასეთი პოზიცია ტექსტში არ არსებობს!", ხოლო else ბლოკში დაბეჭდავ "ასო წარმატებით ამოიღო!". 
 
def get_char(text, position): 

    try:
 
        char = text[position] 
        return char 
    except IndexError:
        print("ასეთი პოზიცია ტექსტში არ არსებობს!") 
    else: 
        print("ასო წარმატებით ამოიღო!") 

        print(get_char("Python", 2))
    
# 3. შექმენი სიმრავლე colors = {"red", "green", "blue"}, try ბლოკში წაშლი მომხმარებლის მიერ input()-ით შეყვანილ ფერს (colors.remove(color)), except KeyError ბლოკში დაიჭერ შეცდომას და დაბეჭდავ "ასეთი ფერი სიმრავლეში არ არის!", ხოლო finally ბლოკში დაბეჭდავ "ოპერაცია დასრულდა".
color = {"red", "green", "blue"}

try: 
    color = input("შეიყვანე ფერი: ") 
    color.remove(color) 
except KeyError: 
    print("ასეთი ფერი სიმრავლეში არ არის!") 
finally: 
    print("ოპერაცია დასრულდა") 
        
print(color)
# 4. დაწერე ფუნქცია calculate_discount(), სადაც მომხმარებელს input()-ით სთხოვ ფასს და ფასდაკლების პროცენტს, try ბლოკში გადაიყვან მათ float() ტიპში და გამოითვლი საბოლოო ფასს, except ValueError ბლოკში დაიჭერ ტექსტის შეყვანას და დაბეჭდავ "შეიყვანეთ მხოლოდ რიცხვები!", ხოლო else ბლოკში დაბეჭდავ ფასდაკლებულ თანხას.
def calculate_discount(): 

try:
    price = float(input("შეიყვანე ფასი: ")) 
    discount = float(input("შეიყვანე ფასდაკლების პროცენტი: ")) 
    final_price = price - (price * discount / 100) 
except ValueError: 
    print("შეიყვანეთ მხოლოდ რიცხვები!") 
else: 
    print("ფასდაკლებული თანხა:", final_price) 

calculate_discount()
# 5. დაწერე ფუნქცია square_elements(lst), სადაც try ბლოკში ციკლით (for) აიყვან სიის ყველა ელემენტს კვადრატში, except TypeError ბლოკში დაიჭერ შეცდომას (თუ სიაში რიცხვის ნაცვლად ტექსტია) და დაბეჭდავ "სია უნდა შეიცავდეს მხოლოდ რიცხვებს!", ხოლო else ბლოკში დაბეჭდავ მიღებულ ახალ სიას.
def square_elements(lst): 

try: 
    new_list = [] 
for element in lst: 
    new_list.append(element ** 2)
except TypeError:
    print("სია უნდა შეიცავდეს მხოლოდ რიცხვებს!") 
else: 
    print("მიღებული ახალი სია:", new_list) 

square_elements([2, 4, 6, 8])
# 6. დაწერე ფუნქცია get_average(numbers, index), სადაც try ბლოკში აიღებ სიიდან ელემენტს მითითებულ ინდექსზე და გაყოფ 100-ს ამ ელემენტზე, except IndexError ბლოკში დაბეჭდავ "ინდექსი არასწორია!", except ZeroDivisionError ბლოკში დაბეჭდავ "ნულზე გაყოფა შეუძლებელია!", ხოლო finally ბლოკში დაბეჭდავ "გამოთვლა დასრულდა". 
def get_average(numbers, index): 
try: 

    element = numbers[index] 
    result = 100 / element 
    print("შედეგი:", result) 
except IndexError: 
    print("ინდექსი არასწორია!") 
except ZeroDivisionError: 
    print("ნულზე გაყოფა შეუძლებელია!") 
finally: print("გამოთვლა დასრულდა") 
get_average([10, 20, 0, 40], 1)