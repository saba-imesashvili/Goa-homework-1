# 2. დაწერე ფუნქცია print_student_info, რომელიც **kwargs-ის გამოყენებით მიიღებს სტუდენტის ინფორმაციას (მაგ: სახელი, ასაკი, კურსი) და გამოიტანს ეკრანზე ფორმატირებულად (Name:”giorgi”...).
def print_student_info(**kwargs):
    for key, value in kwargs.items():
        print(f'{key.capitalize()}: "{value}"')


print_student_info(name="giorgi", age=20, course=2)