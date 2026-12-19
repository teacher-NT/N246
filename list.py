
# lst = [1,2,3,'olma','banan', 'nok']
# lst[3] = 'kakos'
# print(lst)

# print(lst[3])


# sonlar = (1,3,4,42,2,3,4,6,78,4,3,4,65,4)
# print(sonlar.index(4))
# print(sonlar.count(4))


cars = ['Damas', 'Spark', 'Cobalt']

cars.append('Malibu')
# print(cars)

cars.insert(1, 'Gentra')
# print(cars)

cars2 = ['Song Plus', 'Han', 'Roll Roys']
cars.extend(cars2)
# print(cars)

cars.remove("Gentra")
# print(cars)

# k = cars.pop(2)
# print(cars)
# print(k)

# cars.clear()
# print(cars)

# cars.sort()
# print(cars)

numbers = [4,2,6,3,6,9,8]
numbers.sort(reverse=True)
# print(numbers)

numbers2 = numbers.copy()
numbers2.append(10)
print(numbers2)
print(numbers)

numbers3 = numbers
# numbers3.append(10)
# print(numbers3)
# print(numbers)