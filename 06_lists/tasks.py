"""
Тема 6. Списки
"""


# Задание 1
# Создайте список из пяти любимых продуктов.
# Выведите первый, третий и последний элемент.
products = ["бананы","Шашлык","Котлеты","Картошка","Чипсы"]
print(products[0],products[2],products[4])

# TODO: решение


# Задание 2
# Создайте список чисел [3, 7, 1, 9, 4].
# Выведите сумму, минимальное и максимальное число.
numbers = [3, 7, 1, 9, 4]
print(sum(numbers),min(numbers),max(numbers))
# TODO: решение


# Задание 3
# Создайте пустой список.
# Спросите у пользователя три имени и добавьте их в список.
# Выведите итоговый список.
list =[]
name1 = input("Введите имя")
name2 = input("введите второе имя")
name3 = input("Введите третье имя")
list.append (name1)
list.append (name2)
list.append (name3)
print(list)
# TODO: решение 


# Задание 4
# Дан список numbers = [1, 2, 3, 4, 5, 6, 7, 8].
# Создайте новый список только из четных чисел.
number = 0
spisok = []
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
for number in numbers:
    if not number % 2:
        spisok.append(number)
print(spisok)
# TODO: решение


# Задание 5
# Дан список grades = [5, 4, 3, 5, 2, 4, 5].
# Посчитайте среднюю оценку.

grades = [5, 4, 3, 5, 2, 4, 5]
average = 0
counter = 0
for number in grades:
    average = average + number
    counter += 1
print(average/counter)
# TODO: решение


# Задание 6
# Спросите у пользователя пять чисел.
# Добавьте их в список.
# Выведите список в отсортированном виде.
number1 = int(input("Введите число 1 "))
number2 = int(input("Введите число 2 "))
number3 = int(input("Введите число 3 "))
number4 = int(input("Введите число 4 "))
number5 = int(input("Введите число 5 "))
list = []
list.append(number1)
list.append(number2)
list.append(number3)
list.append(number4)
list.append(number5)
print(sorted(list))
# TODO: решение
