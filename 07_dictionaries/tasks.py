"""
Тема 7. Словари
"""


# Задание 1
# Создайте словарь student с ключами:
# name, age, group.
# Выведите каждое значение отдельно.
student = {
    "name": "Anna",
    "age": 18,
    "group": "A1"
}
print(student['name'])
print(student['age'])
print(student['group'])
# TODO: решение


# Задание 2
# Создайте словарь product с ключами title, price, count.
# Посчитайте общую стоимость товара: price * count.
product = {
    "title": "apple",
    "price": 30,
    "count": 112
}
print("Общая стоимость товара:", product["price"]*product["count"])

# TODO: решение


# Задание 3
# Дан словарь user = {"name": "Ivan", "email": "ivan@example.com"}.
# Добавьте ключ age со значением 20.
# Измените email на другой.
# Выведите итоговый словарь.

user = {"name": "Ivan", "email": "ivan@example.com"}
user['age'] = 20
user["email"] = "kolyan4217@gmail.com"
print(user)
# TODO: решение


# Задание 4
# Дан словарь scores = {"Anna": 5, "Ivan": 4, "Maria": 5, "Petr": 3}.
# Выведите имена студентов, у которых оценка 5.

scores = {"Anna": 5, "Ivan": 4, "Maria": 5, "Petr": 3}
for key,value in scores.items():
    if value == 5:
        print(key)
# TODO: решение


# Задание 5
# Спросите у пользователя название страны.
# Есть словарь capitals:
# Russia -> Moscow
# France -> Paris
# Germany -> Berlin
# Если страна есть в словаре, выведите столицу.
# Если нет, выведите "Страна не найдена".
counter = 0
capitals = {
    "Russia": "Moscow",
    "France": "Paris",
    "Germany": "Berlin",
}
country = input("Введите название страны: ")
for key,values in capitals.items():
    if country == key:
        print(values)
    else:
        counter += 1
        if counter == 3:
            print("Страна не найдена")
# TODO: решение


# Задание 6
# Дан текст text = "apple banana apple orange banana apple".
# Посчитайте, сколько раз встречается каждое слово.
# Результат должен быть словарем.

text = "apple banana apple orange banana apple"
word_counter = {}
words = text.split()
for word in words:
    if word in word_counter:
        word_counter[word] += 1
    else:
        word_counter[word] = 1


print(word_counter)
# TODO: решение
