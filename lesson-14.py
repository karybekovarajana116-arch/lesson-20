# #
# from enum import unique
#
# # squares = [x**2 for x in range (1,11) if x % 2 == 0]
# # print(squares)
#
# words = ['python', 'is', 'awesome']
# long  = [w for w in words if len(w) > 5]
# print(long)
#
# text = 'hello'
# letters = {ch for ch in text}
# print(letters)
#
# codes = {ch: ord(ch) for ch in 'abc'}
# print(codes)
#
# numbers = [1,2,3,4,5]
# squares = [x**2 for x in numbers]
# print(squares)
#
# even = [x for x in range(10) if x % 2 ==0]
# print(even)
#
# labels = ['четное' if x % 2 == 0 else 'нечетное' for x in range(5)]
# print(labels)
#
# with open ('number.txt')as f:
#     positives = [int(line) for line in f if int(line) > 0]
# print(positives)
#
# names = ['Аня','Боря','Аня','Катя']
# unique_names = {name for name in names}
# print(unique_names)
#
# words = ['python','is','cool']
# lengts = {w: len(w) for w in words}
# print(lengts)

# squares = [x**2 for x in range (1,11) if x % 2 == 0]
# print(squares)
#
# text = input('Введите строку:')
# unique_str = {char for char in text}
# print(f'Уникальные буквы: {unique_str}')
#
# words = ['hello', 'python']
# lengts = {w: len(w) for w in words}
# print(lengts)
#
# nest = [[1,2], [3,4],[5]]
# flat = [x for sub in nest for x in sub]
# print(flat)
#
# names = ['Katya', 'Ivan']
# emails = [f'{name}@school.com' for name in names]
# print(emails)

text = "Zpv objmfe ju!"
print("".join([chr(ord(c) - 1) if c.isalpha() else c for c in text]))
