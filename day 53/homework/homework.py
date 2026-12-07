# 1. შექმენი ფუნქცია sum_all, რომელიც მიიღებს განსაზღვრული რაოდენობის რიცხვებს *args-ის გამოყენებით და დააბრუნებს მათი ჯამს. 
def sum_all(*args):
    return sum(*args)


print(sum_all(10, 20, 30))
print(sum_all(1, 2, 3, 4, 5))