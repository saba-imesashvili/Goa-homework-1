# 4. დაწერე კოდი, რომელიც ცდილობს გახსნას ფაილი “r” რეჟიმით, ჩასვი ეს ყველაფერი try except-ში, თუ ფაილი არ არსებობს except-ში დაბეჭდეთ “ფაილი ვერ მოიძებნა”, else-ში დაბეჭდეთ ფაილის კონტენტი და finally-ში “პროგრამა დასრულდა”.
try:
    file = open("my_file.txt", "r", encoding="utf-8")

except FileNotFoundError:
    print("ფაილი ვერ მოიძებნა")

else:
    print(file.read())
    file.close()

finally:
    print("პროგრამა დასრულდა")