"""
Тема 11. Классы для интерфейса
"""


# Задание 1
# Создайте модель User с атрибутом name.
# Добавьте метод get_greeting(), который возвращает приветствие.
# Важно: внутри User нельзя использовать input() и print().
class User:
    def __init__(self,name):
        self.name = name

    def get_greeting(self):
        return f"Привет, {self.name}"

user = User("Колян")
print(user.get_greeting())

# TODO: решение


# Задание 2
# Создайте класс ConsoleUserInterface.
# Добавьте метод ask_name(), который спрашивает имя через input().
# Добавьте метод show_message(message), который выводит сообщение через print().
class ConsoleUserInterface:
    def ask_name(self):
        return input("Введите имя: ")
    
    def show_message(self,message):
        print(message)


# TODO: решение


# Задание 3
# Создайте класс App.
# В __init__ он должен принимать interface.
# В методе run() он должен:
# 1. спросить имя через interface;
# 2. создать User;
# 3. показать приветствие через interface.
class App:
    def __init__(self, interface):
        self.interface = interface

    def run(self):
        name = self.interface.ask_name()
        user = User(name)
        self.interface.show_message(user.get_greeting())

interface = ConsoleUserInterface()
app = App(interface)
app.run()

# TODO: решение


# Задание 4
# Создайте модель Task.
# Атрибуты: title, is_done.
# Добавьте метод mark_done().
# Создайте интерфейс ConsoleTaskInterface с методами:
# ask_task_title(), show_task(task).
class Task:
    def __init__(self,title):
        self.title = title
        self.is_done = False

    def __str__(self):
        status = "готово" if self.is_done else "не готово"
        return f"{self.title}: {status}"

    def mark_done(self):
        self.is_done = True

class ConsoleTaskInterface:
    def ask_task_title(self):
        return input("Введите название задачи: ")

    def show_task(self,task):
        status = "готово" if task.is_done else "не готово"
        print(f"{task.title}: {status}")

interface = ConsoleTaskInterface()
task_title = interface.ask_task_title()
task = Task(task_title)
task.mark_done()
interface.show_task(task)


# TODO: решение


# Задание 5
# Создайте класс TaskApp.
# Он должен хранить список задач.
# Через интерфейс он должен уметь добавить задачу и показать все задачи.
# Пока можно без бесконечного меню: просто вызовите методы вручную.
class TaskApp():
    def __init__(self, interface, menu=None):
        self.interface = interface
        self.menu = menu
        self.tasks = []
    
    def add_task(self):
        task_title = self.interface.ask_task_title()
        new_task = Task(task_title)
        self.tasks.append(new_task)
        print("Задача добавлена ")
        
    def show_all_tasks(self):
        if not self.tasks:
            print("Список задач пуст.")
            return

        print("Все задачи:")
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")
            print()
    
    def start(self):
        self.menu.run(self)

interface = ConsoleTaskInterface()
app = TaskApp(interface)
app.add_task()
app.add_task()
app.show_all_tasks()








# TODO: решение


# Задание 6
# Создайте класс Menu.
# Метод show() выводит пункты:
# 1. Добавить задачу
# 2. Показать задачи
# 0. Выход
# Метод ask_choice() возвращает выбор пользователя.
# Подумайте, как этот класс можно использовать внутри TaskApp.
class Menu:
    def show(self):
        print("1. Добавить задачу")
        print("2. Показать задачи")
        print("0. Выход")

    def ask_choice(self):
        return input("Выберите пункт: ")
    def run(self,app):
        while True:
            self.show()
            choice = self.ask_choice()

            if choice == "1":
                app.add_task()
            elif choice == "2":
                app.show_all_tasks()
            elif choice == "0":
                break
            else:
                print()
                print("Неверный выбор. Попробуйте снова.")
                print()


interface = ConsoleTaskInterface()
menu = Menu()
app = TaskApp(interface, menu)
app.start()

# TODO: решение
