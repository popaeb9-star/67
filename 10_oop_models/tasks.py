"""
Тема 10. Классы-модели
"""


# Задание 1
# Создайте модель User.
# Атрибуты: name, email, age.
# Добавьте метод get_info(), который возвращает строку с данными пользователя.
class User:
    def __init__(self,name,email,age):
        self.name = name
        self.email = email
        self.age = age

    def get_info(self):
        return self.name,self.email,self.age
    
user = User("Сергей & Николай", "gbgbdb@gmail.com",18)
print(user.get_info())

# TODO: решение


# Задание 2
# Добавьте в User валидацию возраста.
# Если age меньше 0, выбрасывайте ValueError.
class User:
    def __init__(self,name,email,age):

        if age <= 0:
            raise ValueError("Возраст не может быть меньше нуля")
        
        self.name = name
        self.email = email
        self.age = age

    def get_info(self):
        return self.name,self.email,self.age
    
user = User("Сергей & Николай", "gbgbdb@gmail.com",1)
print(user.get_info())

# TODO: решение


# Задание 3
# Создайте модель Product.
# Атрибуты: title, price, count.
# Добавьте метод get_total_price(), который возвращает price * count.
# Добавьте проверку: price и count не могут быть отрицательными.
class Product:
    def __init__(self, title, price, count):
        if price and count < 0:
            raise ValueError("Цена или количество не может быть меньше нуля ")

        self.title = title
        self.price = price
        self.count = count

    def get_total_price(self):
        return self.price * self.count

product = Product("Book", 0, 4)
print(product.get_total_price())

# TODO: решение


# Задание 4
# Создайте модель Task.
# Атрибуты: title, is_done.
# При создании is_done должен быть False.
# Добавьте методы mark_done() и mark_undone().
class Task:
    def __init__(self, title):
        self.title = title
        self.is_done = False

    def mark_done(self):
        self.is_done = True

    def mark_undone(self):
        self.is_done = False

# TODO: решение


# Задание 5
# Добавьте в Task метод to_dict().
# Он должен возвращать словарь:
# {"title": ..., "is_done": ...}
class Task:
    def __init__(self, title):
        self.title = title
        self.is_done = False

    def mark_done(self):
        self.is_done = True

    def mark_undone(self):
        self.is_done = False

    def to_dict(self):
        return{
            "title": self.title,
            "is_done": self.is_done,
        }
    
Audi = Task("Audi")
Audi.mark_done
print(Audi.to_dict())

# TODO: решение



# Задание 6
# Создайте модель Order.
# Атрибуты: customer_name, products.
# products — список объектов Product.
# Добавьте метод get_total(), который возвращает сумму всех товаров.
class Order:
    def __init__(self, customer_name, products):
        self.customer_name = customer_name
        self.products = products
    
    def get_total(self):
        total = 0
        for i in self.products:
            total += i.get_total_price()
        return total
    

products = [Product("apple", 10, 10), Product("pinapple", 100, 3), Product("orange", 150, 1)]
order = Order("serega", products)

print(order.get_total())

