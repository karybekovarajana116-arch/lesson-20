# Множества
#  set - коллекция только уникальных элементов, порядок не важен
# numbers = [1,2,2,3,4,4,5]
# unique_number = set(numbers)
# print(unique_number)
#
# fruits = {'яблоко','банан'}
# fruits.add('груша')
# fruits.remove('яблоко')
# print(fruits)

# set1 = {'Alex','Gordon','Natalie'}
# set1.add('Bob')
# set1.discard('Tom')
# print(set1)
#
# print('Alex' in set1)
# print('Rex' in set1)
#
# set2 = {'Salta','Ram','Kana'}
# set2.add('Alikhan')
# set2.discard('Max')
# print(set2)

# words = 'кот кот собака пес кот'.split()
# unique = set(words)
# print(unique)

# # | - union соединение
# set1 = {'Kana','Ram','Natalie'}
# set2 = {'Salta','Ram','Kana'}
# print(set1 | set2)
# print(set1.union(set2))
#
# print(set1 & set2)
# print(set1.intersection(set2))
#
# print( set2 - set1)
# print(set1.difference(set2))
#
# print(set1 ^ set2)
# print(set1.symmetric_difference(set2))

# | - объединение (все что есть хотя бы где-то)
#  & - пересечение (только общее)
# -- (разность) только в первом, но не во втором
# ^ - (симметрическая разность) только уникальные для каждого множества
# Frozenset - замороженный set
# allowed = frozenset(['run','save','exit'])
# commands = {allowed: 'Разрешенные команды'}

# numbers = input('Введите числа:').split()
# unique_number = set(numbers)
# print(f'Уникальные числа: {unique_number}')

# names = set(input('Введите имена: ').split())
# target = input('Кого ищем?')
# if target in names:
#     print(f'{target} есть в списке!')
# else:
#     print(f'{target} нет в списке!')

# favorite = set(input("Любимые: ").split())
# school = set(input("В школе: ").split())
# sect = favorite & school
# print(f"Совпадает: {sect}")

# student = set(input("Ожидались: ").split())
# student2 = set(input("Пришли: ").split())
# come = student - student2
# print(f"Не пришли: {come}")

# text = input("Введите текст: ").split()
# unique_words = set(text)
# print(f"Уникальные слова: {unique_words}")
