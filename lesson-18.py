 # наследование и инкапсуляция
# class Animal:
#     def info(self):
#         print('Это животное.')
# class Dog(Animal):
#     def bark(self):
#         print('Гав!')
#
# dog = Dog()
# dog.info()
# dog.bark()

# class Transport:
#     def move(self):
#         print('Транспорт движется.')
# class Car(Transport):
#     def honk(self):
#         print('Бип-бип!')
#
# car = Car()
# car.move()
# # car.honk()
#
# class Device:
#     def turn_on(self):
#         print('Включаюсь')
#
# class Smartphone(Device):
#     def turn_off(self):
#
# class Words:
#     def __init__(self):
#         self._recipe = 'Apple'
#         self.__pin = 1234
# class Secret(Words):
#     def  reveal(self):
#         print(self._recipe)
#         # print(self.__pin)
# s1=Secret()
# s1.reveal()

# class BankAccount:
#     def __init__(self, owner, balance):
#         self._owner = owner
#         self.__balance = balance
#     def deposit(self, amount):
#         self.__balance += amount
#     def get_balance(self):
#         return self.__balance
# acc = BankAccount("Айгуль", 1000)
# # print(acc.__balance)
# print(acc.get_balance())
# class Animal:
#     def __init__(self):
#         print('Я животное')
# class Dog(Animal):
#     def __init__(self):
#         super().__init__()
#         print('Я собака')
# Dog()
# fd
#


# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def info(self):
#         pass
# class Cat(Animal):
#     def info(self):
#         print(f"Это кот по кличке {self.name}")
#         print(f"{self.name} говорит: Мяу!")
# class Dog(Animal):
#     def info(self):
#         print(f"Это собака по кличке {self.name}")
#         print(f"{self.name} говорит: Гав!")
#
# cat = Cat("Том")
# cat.info()
# dog = Dog("Бобик")
# dog.info()
#
# class Transport:
#     def __init__(self):
#         self.__mileage = 0
#     def add_mileage(self, km):
#         self.__mileage += km
#         print(f"Машина проехала {km} км. Текущий пробег: {self.__mileage}")
#     def get_mileage(self):
#         return self.__mileage
# class Car(Transport):
#     pass
# class Bike(Transport):
#     pass
# my_car = Car()
# my_car.add_mileage(100)
#
# class BankAccount:
#     def __init__(self, balance=0):
#         self.__balance = balance
#
#     def deposit(self, amount):
#         self.__balance += amount
#         print(f"Пополнение на {amount}. Новый баланс: {self.__balance}")
#
#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Недостаточно средств")
#     def get_balance(self):
#         return self.__balance
# account = BankAccount(2000)
# account.deposit(2000)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class dProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount

    def show_discount(self):
        print(f"Товар: {self.name}, Цена: {self.price}, Скидка: {self.discount}")
item = dProduct("Наушники", 2000, 400)
item.show_discount()

class Player:
    def __init__(self, hp):
        self._hp = hp
    def take(self, amount):
        self._hp -= amount
class Mage(Player):
    def spell(self):
        print("Маг использует заклинание!")
        self.take(10)
        print(f"Текущее HP: {self._hp}")
class Warrior(Player):
    def attack(self):
        print("Воин атакует мечом!")
        self.take(5)
        print(f"Текущее HP: {self._hp}")
mage = Mage(100)
mage.spell()