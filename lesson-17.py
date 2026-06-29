#  #методы
# class Robot:
#     def __init__(self,name, battery, target):
#         self.name = name
#         self.battery = battery
#
#     def say_hi(self):
#         print(f'Привет, я {self.name}!')
#     #
#     # def charge(self,amount):
#     #     self.battery += amount
#     #     print(f'{self.name} подзарядился на {amount}%. Теперь заряд: {self.battery}%')
#     def move(self, distance):
#         print(f'{self.name} проехал {distance} метров')
#
# r1 = Robot('RoboMax', 80)
# r1.say_hi()

# class Robot:
#     def __init__(self,name, battery, hp=100):
#         self.name = name
#         self.battery = battery
#         self.hp = hp
#
#     def attack(self, target):
#         target.hp -= 10
#         print(f'{self.name} атаковал {target.name}! У {target.name} осталось {target.hp} HP.')
# r1 = Robot('Max', 90)
# r2 = Robot('lex', 60)
# r1.attack(r2)

# class Pet:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def greet(self):
#         print(f'Привет! Меня зовут {self.name}, мне {self.age} года.')
#
# r1 = Pet('Барсик',3)
# r1.greet()
#
# class Player:
#     def __init__(self,name):
#         self.name = name
#
#     def jump(self):
#         print(f'Игрок {self.name} прыгает!')
# r2 = Player('DragonX')
# r2.jump()
#
# class Fighter:
#     def __init__(self,name, hp=100):
#         self.name = name
#         self.hp = hp
#     def attack(self,target):
#         target.hp -= 10
#         print ( f'{self.name} атаковал {target.name}! У {target.name} осталось {target.hp} HP.')
#
# sam = Fighter('Sam', 100)
# max = Fighter('Max', 100)
# sam.attack(max)
#
# class BankAccount:
#     def __init__(self,balance):
#         self.balance = balance
#     def deposit(self,amount):
#         self.balance += amount
#         print(f'Пополнение на {amount} сом. Новый баланс: {self.balance} сом.')
# account = BankAccount(5000)
# account.deposit(3000)
# account.deposit(2000)
#
# class Phone:
#     def __init__(self,battery):
#         self.battery = battery
#     def check_battery(self):
#         if self.battery <= 20:
#             print(f'Внимание! Низкий заряд: {self.battery}')
#         else:
#             print(f'Заряд в норме: {self.battery}')
#
# phone = Phone(15)
# phone.check_battery()

class Pet:
    def __init__(self, name,satiety=50, happiness=50):
        self.name = name
        self.satiety = satiety
        self.happiness = happiness
    def feed(self):
        self.satiety += 20
        self.happiness -= 5
        self._check_limits()
        print(f"{self.name} поел. Сытость: {self.satiety}, Счастье: {self.happiness}")
        self._check_sadness()
    def play(self):
        self.satiety -= 15
        self.happiness += 25
        self._check_limits()
        print(f"{self.name} поиграл. Сытость: {self.satiety}, Счастье: {self.happiness}")
        self._check_sadness()
    def get_status(self):
        print(f"Статус {self.name}: Сытость {self.satiety}, Счастье {self.happiness}")
    def _check_limits(self):
        if self.satiety > 100: self.satiety = 100
        if self.satiety < 0: self.satiety = 0
        if self.happiness > 100: self.happiness = 100
        if self.happiness < 0: self.happiness = 0
    def _check_sadness(self):
        if self.satiety == 0:
            print(f" {self.name} очень голоден!")
        if self.happiness == 0:
            print(f" {self.name} очень грустит!")
my_pet = Pet("Барсик")
my_pet.play()
my_pet.play()
my_pet.get_status()
my_pet.feed()
my_pet.get_status()