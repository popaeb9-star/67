"""
Тема 9. Основы ООП: классы и объекты
"""


# Задание 1
# Создайте класс Student.
# В __init__ сохраните name и age.
# Создайте объект и выведите его имя и возраст.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student = Student("serega", 42)
print(student.name)
print(student.age)
# TODO: решение


# Задание 2
# Добавьте в класс Student метод greet().
# Метод должен возвращать строку:
# Привет, меня зовут <name>.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        print(f"Привет, меня зовут {self.name}")

student = Student("serega", 42)

student.greet()


# TODO: решение


# Задание 3
# Создайте класс Product с атрибутами title и price.
# Добавьте метод get_info(), который возвращает строку:
# <title>: <price> руб.
class Product:
    def __init__(self, title, price):
        self.title = title
        self.price = price
    def get_info(self):
          print(self.title,":",self.price,"руб")
product = Product("book", 500)
product.get_info()
# TODO: решение


# Задание 4
# Создайте класс Rectangle с атрибутами width и height.
# Добавьте метод area(), который возвращает площадь.
# Добавьте метод perimeter(), который возвращает периметр.
class Rectangle:
    def __init__(self,width,height):
        self.width = width
        self.height = height
    def area(self):
        print("Площадь:",self.width*self.height)
    def perimeter(self):
        print("периметр:",(self.width+self.height)*2)

x = Rectangle(10,5)
x.area()
x.perimeter()
# TODO: решение


# Задание 5
# Создайте класс BankAccount.
# Внутри храните owner и balance.
# Добавьте методы deposit(amount) и withdraw(amount).
# deposit увеличивает баланс.
# withdraw уменьшает баланс, если денег достаточно.
class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount   

    def withdraw(self,amount):
        if self.balance > 0 and self.balance>=amount:
            self.balance = self.balance - amount
            
serega = BankAccount("serega",100)
serega.deposit(1000)
serega.withdraw(1100)
print(serega.balance)
        

        

# TODO: решение


# Задание 6
# Создайте несколько объектов Student и положите их в список.
# С помощью цикла выведите информацию о каждом студенте.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("serega", 42)
student2 = Student("kolyan", 55)
student3 = Student("Dimas", 13)
 
# TODO: решение
