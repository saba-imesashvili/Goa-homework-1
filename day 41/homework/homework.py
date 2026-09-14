# 1. გაასწორეთ შემდეგი კოდი
#      x=open(“text.txt”,”w”)
#      x.write(“Hello World”)
#      print(x.read())
x = open("text.txt", "w")
x.write("hello worid!")
x.close()

x = open("text.txt","r")
print(x.read())
x.close()
# 2.  შექმენი to do პროგრამა, რომელიც ელოდება მომხმარებლის შემოყვანილ ინფრომაციას(input), შემდგომ დაიმახსოვრებს ფაილში, 2-3ჯერ სხვადასხვა ტექსტი შეიყვანე და დარწმუნდი რომ ყველა ჩანაწერი შენახულია
while True:
    task = input("შეიყვანე დავალება: ")

    with open("todo.txt", "a") as file:
        file.write(task + "\n")

    print("დავალება შეინახე!")

    choice = input("გინდა კიდევ დამატება?: ")

    if choice == "no":
        break
# 3.   დაწერე ფუნქცია log_user_activity(username, action), რომელიც იღებს მომხმარებლის სახელს და მოქმედებას, შემდეგ კი ამ ინფორმაციას ინახავს activity.log ფაილში. თითოეული ჩანაწერი ფაილში უნდა გამოიყურებოდეს მსგავსად: User: [username] | Action: [action] 
def log_user_activity(username, action):
    with open("activity.log", "a") as file:
        file.write(f"User: {username} | Action: {action}\n")


log_user_activity("Saba", "Login")
log_user_activity("Gio", "Logout")
log_user_activity("Nika", "Viewed profile")
# 4. ახსენით რა დანიშნულება აქვს თითოეულ რეჟიმს? (a,w,r,b,rb,wb,r+)

# a -  რეჟიმი , დანიშნულება                              
# r - ფაილის წაკითხვა                          
# w - ფაილში ჩაწერა — ძველი მონაცემები იშლება 
# a - ფაილის ბოლოში ახალი ინფორმაციის დამატება 
# b - Binary რეჟიმი                            
# rb - Binary ფაილის წაკითხვა                   
# wb - Binary ფაილში ჩაწერა                     
# r+ - ფაილის წაკითხვა და ჩაწერა                


# 5.  რა განსხვავება არის a და w რეჟიმში?
# w — ფაილში ახალი ინფორმაციის ჩაწერისას ძველი ინფორმაცია იშლება.

# a — ძველ ინფორმაციას არ შლის და ახალს ბოლოში ამატებს.

# 6.  შექმენით პროგრამა რომელიც ციკლშია ჩასმული და  მომხმარებელს თხოვს შემოიყვანოს მოსწავლეთა რაოდენობა, კოდი უნდა გაეშვას მოსწავლეთა რაოდენობის მიხედვით, პროგრამაში მომხმარებელმა უნდა შემოიყვანოს name და hasHomework, შემდეგ ეს ყველაფერი ფაილში უნდა დაემატოს. ფორმატი: Name | hasHomework
students = int(input("შეიყვანე მოსწავლეთა რაოდენობა: "))

with open("students.txt", "a") as file:

    for i in range(students):
        name = input("შეიყვანე მოსწავლის სახელი: ")
        hasHomework = input("აქვს თუ არა დავალება? (True/False): ")

        file.write(f"{name} | {hasHomework}\n")

print("ყველა ინფორმაცია შენახულია!")