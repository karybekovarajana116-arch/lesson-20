 # Dunder-методы
# class Robot:
#     def __init__(self, name):
#         self.name = name
#     def __str__(self):
#             return f'{self.name}'
# r = Robot("Max")
# print(r)

# __add__ = добавление
# a + b
# a.__add__(b)

# class Wallet:
#     def __init__(self, amount):
#         self.amount = amount
#     def __add__(self, other):
#         return Wallet(self.amount + other.amount)
#     def __str__(self):
#         return f'Кошелек: {self.amount} сом'
#
# w1 = Wallet(1000)
# w2 = Wallet(500)
# print(w1 + w2)

# x = 'Hello'
# print(len(x))
#
# print(str(x))
# print(repr(x))
# y = [1,2,3,4]
# print(str(y))
# print(repr(y))


# Часто используемые dunder-методы (табличка)
# | Метод | Что делает | Когда вызывается |
# | _init_ | Инициализация объекта | при создании obj = Класс () |
# | _str_ | Красивый print (obj | print (obj |
# | _repr_ | Представление для дебага | просто в интерактиве /
# | _add_ | Сложение объектов obj1 + obj2 |
# | _еа_ | Проверка на равенство | obj1 == obj2 |
# | _len_ | Длина объекта | len (obj) |
# | _getitem_ | Индексация объекта | obj[ index] |

class Animal:
    def __init__(self, name,who,age):
        self.name = name
        self.who = who
        self.age = age
    def __str__(self):
        return f'{self.who} {self.name}, {self.age} года'
a1 = Animal('Барсик','Кот','3')
print(a1)

class BankAccount:
    def __init__(self,amount):
        self.amount = amount
    def __add__(self,other):
        return BankAccount(self.amount+other.amount)
    def __str__(self):
        return f'BankAccount: {self.amount}'

b1 = BankAccount(1000)
b2 = BankAccount(500)
print(b1+b2)

class Fighter:
    def __init__(self,level,fighters):
        self.level = level
        self.fighters = fighters
    def __eq__(self,other):
        return self.level == other.level and self.fighters == other.fighters

f1 = Fighter(10, 'Warrior')
f2 = Fighter(10, 'Warrior')
f3 = Fighter(5, 'Mage')
print(f1==f2)
print(f1==f3)

class Team:
    def __init__(self, players):
        self.players = players

    def __getitem__(self, index):
        return f"Игрок: {self.players[index]}"

    def __len__(self):
        return len(self.players)
team = Team(["Viper", "Warrior", "Mage"])
print(team[0])
print(len(team))


# __getitem__ -позволяет обращаться к обьекту класса