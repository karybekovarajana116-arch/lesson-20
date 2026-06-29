 # классы и обьекты
# class Robot:
#     pass


# __init__ -- запускается при запуске обьекта
#  self -- ссылка на сам обьект
# name,battery -- параметры при создании
# self.name = name -- сохраняем данные при создании
#
# class Robot:
#     def __init__(self, name, battery):
#         self.name = name
#         self.battery = battery
#
# r1 = Robot("RoboMax", 80)
# print(r1.name)
# print(r1.battery)
#
# # классы =  одна переменная = один умный обьект
# # self - указывает на обьект
# class thing:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# r2 = thing("Earing", 300)
# print(r2.name)
# print(r2.price)
#
# class Pet:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# r1 = Pet("Барсик", 3)
# print('Имя питомца: ', r1.name)
# print('Возраст: ', r1.age)
#
# class Car:
#     def __init__(self, model, year):
#         self.model = model
#         self.year = year
#
# r2 = Car('BMW M5', '2022')
# print('Модель: ', r2.model)
# print('Год выпуска: ', r2.year)
#
# class Player:
#     def __init__(self, name, life):
#         self.name = name
#         self.life = life
#
# r3 = Player('DragonX', '100')
# print('Игрок: ', r3.name)
# print('HP: ', r3.life)
#
# class Phone:
#     def __init__(self, name, pam):
#         self.name = name
#         self.pam = pam
#
# r4 = Phone('Samsung', '128 ГБ')
# print(f'Телефон:', r4.name, r4.pam)
#
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# r5 = Product('Наушники','1500 сом')
# print('Товар: ', r5.name)
# print('Цена: ', r5.price)

class Hero:
    def __init__(self,name, role, health, mana, gold):
        self.name = name
        self.role = role
        self.health = health
        self.mana = mana
        self.gold = gold

hero1 = Hero("Торин", 'Воин', "250", 50, 100)
hero2 = Hero('Элдон','Маг','100','250','80')
hero3 = Hero('Лиана','Лучник','180','120','150')
hero4 = Hero('Гаррок','Воин','300','30','60')
hero5 = Hero('Селеста','Маг','120','300','200')

heroes = [hero1, hero2, hero3, hero4, hero5]

for hero in heroes:
    print(f"{hero.role} {hero.name} имеет {hero.health} HP, "
          f"{hero.mana} MP и {hero.gold} золота.")

# Воин Торин имеет 250 HP, 50 MP и 100 золота.
# Маг Элдон имеет 100 HP, 250 MP и 80 золота.
# Лучник Лиана имеет 180 HP, 120 MP и 150 золота.
# Воин Гаррок имеет 300 HP, 30 MP и 60 золота.
# Маг Селеста имеет 120 HP, 300 MP и 200 золота.