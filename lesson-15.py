import random
import math
from datetime import datetime

price1 = 100
price2 = 50

data = {}

def check_car(car):
    car = car.upper()

    if len(car) < 5 or len(car) > 10:
        return False

    if " " in car:
        return False

    return car.isalnum()


def gen_ticket():
    while True:
        ticket = random.randint(100000, 999999)
        if ticket not in data:
            return ticket


def calc(start, end):
    sec = (end - start).total_seconds()
    h = math.ceil(sec / 3600)

    if h <= 1:
        return price1
    else:
        return price1 + (h - 1) * price2


def issue():
    car = input("Введите номер машины: ").upper()

    if not check_car(car):
        print("Ошибка: Неверный формат номера машины.")
        return

    ticket = gen_ticket()
    time = datetime.now()

    data[ticket] = {
        "car": car,
        "time": time,
        "paid": False
    }

    print("\nТалон выдан")
    print("Номер талона:", ticket)
    print("Номер машины:", car)
    print("Время выдачи:", time.strftime("%Y-%m-%d %H:%M:%S"))


def pay():
    try:
        ticket = int(input("Введите номер талона: "))
    except ValueError:
        print("Ошибка: Введите только цифры.")
        return

    if ticket not in data:
        print("Ошибка: Талон не найден.")
        return

    if data[ticket]["paid"]:
        print("Ошибка: Талон уже оплачен.")
        return

    start = data[ticket]["time"]
    end = datetime.now()

    sec = int((end - start).total_seconds())
    h = sec // 3600
    m = (sec % 3600) // 60
    s = sec % 60

    summa = calc(start, end)

    data[ticket]["paid"] = True

    print("\nСчет к оплате")
    print("Номер талона:", ticket)
    print("Номер машины:", data[ticket]["car"])
    print("Время въезда:", start)
    print("Время выезда:", end)
    print(f"Продолжительность: {h} ч {m} мин {s} сек")
    print(f"Стоимость: {summa} сом")


while True:
    print("\n Парковка")
    print("1. Выдача талона")
    print("2. Сдача талона")
    print("3. Выход")

    x = input("Ваш выбор: ")

    if x == "1":
        issue()

    elif x == "2":
        pay()

    elif x == "3":
        print("Программа завершена.")
        break

    else:
        print("Ошибка: Неверный выбор.")