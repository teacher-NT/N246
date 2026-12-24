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

# add_nums2()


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


# def func(*k):
#     if len(k) > 3:
#         print("Endi oshib ketdi")
#         return
#     print(k)

# func(1,2,3,4,5,6)

# for i in range(10, 20, 2):
#     print(i)


# def func2(**kwargs):
#     print(kwargs['ism'])

# func2(a=3, b=8, c=4, ism='Ali', yosh=19, manzil='Toshkent')


def func3(a,b):
    return a+b

func4 = lambda a,b: a+b
print(func4(2,3))

func4 = lambda a,b: a-b
print(func4(4,20))