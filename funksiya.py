import os
os.system("cls || clear")
# Oddiy funksiya
def say_hello():
    print("Salom hammaga")

# say_hello()
# say_hello()
# say_hello()


# Paramaetrli funksiya
def add_nums(a, b):
    print(a+b)

# add_nums(5,7)


# Parametrli funksiya tiplarni yozish bilan
def add_nums2(a:int, b:int) -> int:
    print(a+b)

add_nums2()


# Return funksiya
def power(a, b):
    c = a ** b
    n = a+b
    m = a*b
    return c,n,m

# k1,k2,k3 = power(2, 4)
# print(k1, k2, k3)

# a = power(2,5)
# print(a)
# print(power(2, 4))