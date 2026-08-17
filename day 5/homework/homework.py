# 1) ლუწ-კენტობა
num_check = int(input("Enter a number to check odd/even: "))
if num_check % 2 == 0:
    print("ლუწია")
else:
    print("კენტია")

# 2) შუქნიშანი
light = input("შეიყვანეთ შუქნიშნის ფერი: ")
if light == "მწვანე":
    print("წადი")
elif light == "ყვითელი":
    print("მოემზადე")
else:
    print("გაჩერდი")

# 3) if-else-elif მუშაობა:
# ეს არის პირობითი კონსტრუქციები. 'if' ამოწმებს პირველად პირობას, თუ ის ჭეშმარიტია (True), ასრულებს შიდა კოდს.
# 'elif' (else if) გამოიყენება დამატებითი ალტერნატიული პირობების შესამოწმებლად, თუ წინა პირობა მცდარი აღმოჩნდა.
# 'else' სრულდება მაშინ, როდესაც არცერთი ზემოთ ჩამოთვლილი პირობა არ აღმოჩნდა ჭეშმარიტი.

# 4) and-or მუშაობა:
# 'and' ოპერატორი აბრუნებს True-ს მხოლოდ მაშინ, თუ მისი ორივე მხარე ჭეშმარიტია (True და True).
# 'or' ოპერატორი აბრუნებს True-ს, თუ ერთი პირობა მაინც არის ჭეშმარიტი (ან მარცხენა, ან მარჯვენა, ან ორივე).

# 5) ორი დადებითი რიცხვის შემოწმება
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
if n1 > 0 and n2 > 0:
    print("ორივე დადებითია")
elif n1 > 0 or n2 > 0:
    print("მხოლოდ ერთი დადებითი რიცხვია")
else:
    print("არცერთი არ არის დადებითი")

# 6) უდრის თუ არა 10-ს
check_10 = int(input("Enter a number: "))
if check_10 == 10:
    print("რიცხვი არის 10 ის ტოლი")
else:
    print("რიცხვი არ არის 10 ის ტოლი")

# 7) სტუდენტური ბარათი და ასაკი
age_stud = int(input("ასაკი: "))
has_card = input("გაქვთ სტუდენტური ბარათი? (yes/no): ").lower() == 'yes'

if age_stud < 18 or has_card:
    print("დანაზოგი გაქვს!")
elif age_stud >= 60 and not has_card:
    print("პენსიონერის ფასდაკლება გაქვს!")
else:
    print("ფასდაკლება არ გეკუთვნის.")

# 8) იყოფა თუ არა უნაშთოდ
div1 = int(input("Enter dividend: "))
div2 = int(input("Enter divisor: "))
if div2 != 0 and div1 % div2 == 0:
    print("იყოფა უნაშთოდ")
else:
    print("არ იყოფა ან ნულზე გაყოფა შეუძლებელია")

# 9) ასაკი და გულისცემა
pulse_age = int(input("Age: "))
heart_rate = int(input("Heart rate: "))
if pulse_age < 30 and heart_rate < 140:
    print("შეგიძლიათ მეტი ივარჯიშოთ")
elif pulse_age >= 30 and heart_rate > 170:
    print("დასვენება გჭირდებათ")
else:
    print("აქტივობის დონე ნორმალურია")

# 10) წონის შეფასება
w_age = int(input("შეიყვანეთ ასაკი: "))
weight = float(input("შეიყვანეთ წონა: "))

if w_age < 10:
    if weight < 20: print("წონა დაბალია")
    elif 20 <= weight <= 40: print("წონა ნორმალურია")
    else: print("წონა მაღალია")
elif 10 <= w_age <= 17:
    if weight < 40: print("წონა დაბალია")
    elif 40 <= weight <= 65: print("წონა ნორმალურია")
    else: print("წონა მაღალია")
else:
    if weight < 50: print("წონა დაბალია")
    elif 50 <= weight <= 9