"""
Тема 12. Основные принципы ООП
"""


# Задание 1. Инкапсуляция
# Создайте класс BankAccount.
# Внутри храните _owner и _balance.
# Добавьте методы:
# deposit(amount)
# withdraw(amount)
# get_balance()
# Нельзя пополнять или снимать сумму меньше или равную 0.
# Нельзя снять больше, чем есть на балансе.
class BankAccount:
    def __init__(self,owner, balance):

        self._owner = owner
        self._balance = balance

        if balance < 0:
            raise ValueError("Баланс не может быть отрицательным")


    def deposit(self,amount):

        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        
        self._balance += amount

    def withdraw(self,amount):

        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        
        if amount > self._balance:
            raise ValueError("Недостаточно средств")
        
        self._balance -= amount
    
    def get_balance(self):
        return self._owner, self._balance

account1 = BankAccount("Серега", 1242134)
account2 = BankAccount("калян", 12424)

account2.deposit(200)
account2.withdraw(1240)

print(account2.get_balance())
# TODO: решение


# Задание 2. Инкапсуляция в модели
# Создайте класс Product.
# Внутри храните _title и _price.
# Добавьте метод set_price(price), который меняет цену.
# Цена не может быть отрицательной.
# Добавьте метод get_info(), который возвращает строку с названием и ценой.
class Product:

    def __init__(self, title, price):

        self._title = title
        self._price = price 

    def set_price(self,price):

        self._price = price

        if price < 0:
            raise ValueError("Цена должна быть положительной")
        
    def get_info(self):
        return self._title, self._price
    
product1 = Product("чебурек", 56)
product2 = Product("чебупицца", 146)
product3 = Product("чебумег", 256)

product2.set_price(199)

print(product2.get_info())

# TODO: решение


# Задание 3. Наследование
# Создайте класс User с атрибутом name и методом get_role().
# get_role() должен возвращать "user".
# Создайте класс Admin, который наследуется от User.
# Переопределите get_role(), чтобы он возвращал "admin".
class User:

    def __init__(self,name):
        self.name = name

    def get_role(self):
        return "user"
class Admin(User):

    def get_role(self):
        return "Admin"
    
user = User("SEREGA")
admin = Admin("KOLYAN")

print(user.get_role())

# TODO: решение


# Задание 4. Наследование и расширение поведения
# Создайте класс Employee с атрибутами name и salary.
# Добавьте метод get_info().
# Создайте класс Manager, который наследуется от Employee.
# Добавьте Manager атрибут department.
# Переопределите get_info(), чтобы он возвращал имя, зарплату и отдел.

class Employee:

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary
    
    def get_info(self):
        return self.name, self.salary
    
class Manager(Employee):

    def __init__(self, name, salary,department):
        self.name = name
        self.salary = salary
        self.department = department

    def get_info(self):
        return self.name, self.salary, self.department
    
employee = Employee("колян", 70000)
manager1 = Manager("серега", 150000, "saseas")
manager2 = Manager("димка", 12412, "prodaji")

print(manager2.get_info())

# TODO: решение


# Задание 5. Полиморфизм
# Создайте классы EmailNotifier и SmsNotifier.
# В каждом классе должен быть метод send(message).
# EmailNotifier возвращает строку "Email: <message>".
# SmsNotifier возвращает строку "SMS: <message>".
# Создайте функцию notify(notifier, message), которая вызывает notifier.send(message).
# Проверьте функцию с объектами обоих классов.
class EmailNotifier:

class SmsNotifier:


# TODO: решение


# Задание 6. Абстракция
# Создайте классы MemoryStorage и ConsoleStorage.
# У каждого должен быть метод save(item).
# MemoryStorage сохраняет элементы в список.
# ConsoleStorage выводит элемент на экран.
# Создайте функцию save_item(storage, item), которая вызывает storage.save(item).
# Проверьте функцию с обоими хранилищами.


# TODO: решение


# Задание 7. Композиция
# Создайте класс Engine с методом start().
# Метод возвращает "Двигатель запущен".
# Создайте класс Car.
# Внутри Car должен храниться объект Engine.
# Метод Car.start() должен запускать двигатель и возвращать результат.


# TODO: решение
