# try:
#     a = int(input('Введите число:'))
#     print(10 / a)
# except:
#     print("Что-то пошло не так, но программа не рухнула!")

# try:
#     a = int(input('Введите первое число:'))
#     b = int(input('Введите второе число:'))
#     print(a / b)
# except ValueError:
#     print('Пожалуйста, вводите только числа!')
# except ZeroDivisionError:
#     print('На ноль делить нельзя, это математика!')

# try:
#     f = open('myfile.txt')
#     data = f.read()
# except FileNotFoundError:
#     print('Файл не найден. Проверь имя!')
# else:
#     print('Файл прочитан успешно!')
# finally:
#     print('Работа с файлом завершена.')
#
# age = int(input('Сколько тебе лет?'))
# if age < 0:
#     raise ValueError('Возраст не может быть отрицательным!')

try:
    a = int(input('Введите первое число:'))
    b = int(input('Введите второе число:'))
    print(a/b)
except ValueError:
    print('Вводите только числа!')
except ZeroDivisionError:
    print('Ошибка! На ноль делить нельзя!!')


name = input('Введите имя файла:')
try:
    f = open(name, 'r')
    data = f.read()
except FileNotFoundError:
    print('Файл не найден. Проверь имя!')
else:
    print('Файл прочитан успешно!')
    print(data)
    f.close()
finally:
    print('Работа с файлом завершена.')


try:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    op = input("Выберите операцию (+, -, *, /): ")

    if op == '+':
        print(num1 + num2)
    elif op == '-':
        print(num1 - num2)
    elif op == '*':
        print(num1 * num2)
    elif op == '/':
        print(num1 / num2)
    else:
        print("Ошибка: неизвестная операция!")

except ValueError:
    print("Ошибка: некорректный ввод!")
except ZeroDivisionError:
    print("Ошибка: на ноль делить нельзя!")


try:
    with open('myfile.txt', 'w') as file:
        file.write('Hello World!')
    print('Строка успешно записана!')
except Exception as e:
    print(f'Произошла ошибка: {e}')
finally:
    print('Работа завершена.')


try:
    age = int(input('Сколько тебе лет?'))
    if age < 0:
        raise ValueError('Возраст не может быть отрицательным!')
    print(f'Ваш возраст: {age}')
except ValueError as e:
    print(f'Ошибка: {e}')