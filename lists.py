import random

numbers = [12, 7, 18, 5, 9, 14, 21, 8, 30, 11, 4, 15]

print('----каждый второй начинай с первого')
print(numbers[::2])

print('-реверс--')

print(numbers[::-1])

print('--вывожу кто не делится на 3--')
for num in numbers:
    if num % 3 == 0:
        numbers.remove(num)

print(numbers)

fruits = ('яблоко', 'банан', 'груша', 'апельсин', 'банан', 'киви', 'банан', 'слива')
print(fruits.index('банан'))
print(fruits.count('банан'))

fruits1 = ()

for i in fruits:
    fruits1 += (i, i)
print(fruits1)

set1 = {2, 4, 6, 8, 10, 12}
set2 = {6, 8, 10, 14, 16, 18}

print('----пересечение')
print(set1.intersection(set2))
print(set1 & set2)

print('---объединение множеств----')
print(set1.union(set2))
print(set1 | set2)

print(set1 - set2)
print(set1.difference(set2))
print('-----подмножество')
print(set1.issubset(set2))

print('------DICT------')

dic = {'Иван': [5, 4, 5], 'Петр': [3, 4, 4], 'Мария': [5, 5, 4], 'Ольга': [4, 5, 5]}

print(dic.keys())

dic.update({'Анна': [5, 5, 5]})
print(dic)

dic.pop('Петр')
print(dic)

for name, notes in dic.items():
    avg = round(sum(notes) / len(notes), 3)
    print(f'{name}: средний балл = {(avg)}')

new_dic = {'Елена': [5, 4, 5], 'Дмитрий': [4, 3, 5], 'Сергей': [5, 5, 5]}
dic.update(new_dic)

print(dic)


num = random.randint(1, 10)
count_try = 0

while True:
    n = int(input('Угадай число: '))
    count_try += 1
    if n == num:
        print(f'Поздравляю! Вы угадали число {num} c {count_try} попыток')
        break
    if n > num:
        print('Меньше!')
    if n < num:
        print('Больше!')


