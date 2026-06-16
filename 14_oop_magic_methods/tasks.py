"""

Тема 14. Магические методы
"""


# Задание 1
# Создайте класс City с атрибутами name и population.
# Добавьте метод __str__(), который возвращает:
# Город <name>, население: <population>
# Создайте город и выведите его через print().
class City:
    
    def __init__(self, name, population):
        self.name = name
        self.population = population

    def __str__(self):
        return f"Город: {self.name}, Население: {self.population}"
    
city = City("Moscow", 15000000)
print(city)
# TODO: решение


# Задание 2
# Создайте класс Movie с атрибутами title и year.
# Добавьте метод __repr__(), который возвращает строку:
# Movie(title='<title>', year=<year>)
# Проверьте вывод объекта.

class Movie:
    
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def __repr__(self):
        return f"Movie(title={self.title!r}, year={self.year})"
    
movie = Movie("Friday 13th", 2007)
print(movie)
# TODO: решение


# Задание 3
# Создайте класс Point с атрибутами x и y.
# Добавьте метод __eq__(), чтобы две точки считались равными,
# если у них одинаковые x и y.
# Проверьте сравнение двух объектов через ==.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


point1 = Point(799, 1221)
point2 = Point(792, 1221)

print(point1 == point2)

# TODO: решение


# Задание 4
# Создайте класс Playlist.
# Внутри храните список songs.
# Добавьте метод add_song(song).
# Добавьте метод __len__(), чтобы len(playlist) возвращал количество песен.

class Playlist:
    def __init__(self):
        self.songs = []
        
    def add_song(self, songs):
        self.songs.append(songs)
    
    def __len__(self):
        return len(self.songs)
    
playlist = Playlist()
playlist.add_song("шаришь")
playlist.add_song("ЛВЫА")

print(len(playlist))

# TODO: решение


# Задание 5
# Создайте класс Package с атрибутами code и weight.
# Добавьте метод __lt__(), чтобы посылки сравнивались по весу.
# Проверьте выражение package1 < package2.

class Package:
    def __init__(self, code, weight):
        self.code = code
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight


package1 = Package("Python", 15000)
package2 = Package("markDown", 1000)

print(package1 > package2)

# TODO: решение


# Задание 6
# Создайте класс Wallet с атрибутами owner и amount.
# Добавьте __str__(), который возвращает:
# Кошелек <owner>: <amount> руб.
# Добавьте __eq__(), который сравнивает кошельки по owner и amount.

class Wallet:
    def __init__(self, owner, amount):
        self.owner = owner
        self.amount = amount

    def __str__(self):
        return f"Кашель: {self.owner}: {self.amount} Руб."
    
    def __eq__(self, other):
        return self.owner == other.owner and self.amount and other.amount

wallet1 = Wallet("Колян", 62)
wallet2 = Wallet("Серый", 62)

print(wallet1 == wallet2)
print(wallet1)
    
# TODO: решение
