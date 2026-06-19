"""
Тема 13. Атрибуты класса и атрибуты объекта
"""


# Задание 1
# Создайте класс Course.
# У класса должен быть атрибут класса platform со значением "Stepik".
# В __init__ сохраните title как атрибут объекта.
# Создайте два курса и выведите их названия и platform.
class Course:
    platform = "Stepik"
    def __init__(self,title):
        self.title = title
course1 = Course("Python для начинающих")
course2 = Course("Алгоритмы и структуры данных")

print(f"Курс: {course1.title}, Платформа: {Course.platform}")
print(f"Курс: {course2.title}, Платформа: {Course.platform}")

# TODO: решение


# Задание 2
# Создайте класс Ticket.
# У класса должен быть атрибут класса currency со значением "руб.".
# В __init__ сохраните event_name и price.
# Добавьте метод get_info(), который возвращает строку:
# Билет на <event_name>: <price> <currency>

class Ticket:
    currency = "Руб"
    def __init__(self,event_name,price):
        self.event_name = event_name
        self.price = price

    def get_info(self):
        return f"Билет на {self.event_name}: {self.price} {self.currency}"

ticket1 = Ticket("Макак", 100)

print(ticket1.get_info())
        

# TODO: решение


# Задание 3
# Создайте класс Visit.
# Добавьте атрибут класса total_visits со значением 0.
# При создании каждого объекта увеличивайте Visit.total_visits на 1.
# Создайте несколько посещений и выведите Visit.total_visits.

class Visit:
    total_visits = 0
    def __init__(self):

        Visit.total_visits +=1

v1 = Visit()
v2 = Visit()
print(Visit.total_visits)

# TODO: решение


# Задание 4
# Создайте класс Delivery.
# Добавьте атрибуты класса STATUS_WAITING = "waiting" и STATUS_SENT = "sent".
# При создании доставки status должен быть STATUS_WAITING.
# Добавьте метод send(), который меняет status на STATUS_SENT.

# class Delivery:
#     STATUS_WAITING = "waiting"
#     STATUS_SENT = "sent"
#     def __init__(self, status):
#         self.status = status
#         self.status = self.STATUS_WAITING

#     def wait(self):
#         return self.status

#     def send(self):
#         self.status = self.STATUS_SENT
#         return self.status
        
# delivery1 = Delivery()
# TODO: решение


# Задание 5
# Создайте класс Laptop.
# У класса должен быть атрибут класса warranty_months.
# У объекта должны быть model и owner.
# Создайте несколько ноутбуков и покажите, что warranty_months общий для всех.

class Laptop:
    warranty_months = "12 Месяцев"
    def __init__(self,model,owner):
        self.owner = owner
        self.model = model

    def read(self):
        return f"Ноутбук: {self.model}, Владелец: {self.owner},Гарантия: {self.warranty_months}"

laptop1 = Laptop("MSI","Макак")
laptop2 = Laptop("Gigabyte","Какам")

print(laptop1.read())       
print(laptop2.read())

# TODO: решение


# Задание 6
# Создайте класс Message.
# У класса должен быть атрибут total_sent.
# Каждый новый объект увеличивает total_sent.
# Добавьте метод get_total_sent(), который возвращает общее количество созданных сообщений.


# TODO: решение
