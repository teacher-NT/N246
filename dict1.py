import os
os.system("cls || clear")

car = {
    "brand": "Bugatti",
    "model": "Veron",
    "yil": 2016,
    "narx": 3_000_000
}

car['rang'] = 'qizil'

# print(car)
# car["brand"] = 'GM'
# print(car["brand"])
# print(car['ism'])

# if "Bugatti" in car:
#     print("Bor")
# else:
#     print("Yo'q")

# for i in car:
#     print(i, car[i])


# print(car.get("brand", "Bunday kalit yo'q"))

# print(car.keys())
# print(car.values())

# k = car.pop("narx")
# print(k)
# print(car)


# k = car.popitem()
# print(k)
# print(car)

# print(car.items())

# for k, q in car.items():
#     print(k, q)


# car['rang'] = 'qora'
# car['yil'] = 2020
# car["narx"] = 4_000_000

car.update({"rang": "qora", "yil":2020, "narx":4_000_000})
print(car)