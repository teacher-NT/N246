import os
os.system("cls || clear")

def say_hello():
    print("Salom hammaga")

def add_nums(a, b):
    print(a+b)

def add_nums2(a:int, b:int) -> int:
    print(a+b)

def power(a, b):
    c = a ** b
    n = a+b
    m = a*b
    return c,n,m

# say_hello()
# say_hello()
# say_hello()

# add_nums(5,7)

# k1,k2,k3 = power(2, 4)
# print(k1, k2, k3)

# a = power(2,5)
# print(a)
# print(power(2, 4))

add_nums2()