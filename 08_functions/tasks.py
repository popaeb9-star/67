"""
Тема 8. Функции
"""


# Задание 1
# Напишите функцию greet(name), которая выводит:
# Привет, <name>!
# Вызовите функцию три раза с разными именами.
def greet(name):
    print("Hello", name + "!")
greet("ivan")
greet("anna")
greet("dimka")
# TODO: решение


# Задание 2
# Напишите функцию add(a, b), которая возвращает сумму двух чисел.
# Вызовите функцию и выведите результат.
def add(a,b):
    return a+b
print(add(5,8))

# TODO: решение


# Задание 3
# Напишите функцию is_even(number), которая возвращает True,
# если число четное, и False, если нечетное.
# Проверьте функцию на нескольких числах.
def is_even(number):
    if not number % 2:
        print("Число Чётное")
        return True
    else: 
        print("Число не чётное")
        return False
is_even(1)
is_even(4)
is_even(2)
# TODO: решение


# Задание 4
# Напишите функцию get_max(a, b, c), которая возвращает наибольшее
# из трех чисел.
def get_max(a,b,c):
    print(max(a,b,c))
get_max(109,5,6)


# TODO: решение


# Задание 5
# Напишите функцию count_vowels(text), которая считает количество
# гласных букв в строке.
# Можно считать гласными: a, e, i, o, u, y.

def count_vowels(text):
   counter = 0
   for letter in text:
        if letter in ("aeiouy"):
            counter += 1
            return counter
print(count_vowels("london"))
#count_vowels("counters")
# TODO: решение


# Задание 6
# Напишите функцию calculate_total(price, count, discount=0).
# Функция должна возвращать итоговую стоимость:
# price * count минус скидка в процентах.
# Пример: price=100, count=3, discount=10 -> 270.
def calculate_total(price,count,discount=0):
    return int(price * count - price*count/discount)
print(calculate_total(100,3,10))
# TODO: решение
