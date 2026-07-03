import random as rd
from string import ascii_letters

# salary = [[60, 80, 70], [99, 102, 122]]
# workers = 12
# months = 3
# salary = []
# for w in range(workers):
#     salary.append(rd.choices(range(60, 151, 56), k=months))
#     for m in range(months):
#         salary[w].append(rd.randint(60, 150))
# print(salary)
#
#
# l = [22, 33, 44, 55, 77, 88]
# res = []
# for i in l:
#     if i % 2 == 0:
#         res.append(i ** 2)
# print(res)
#
# res = [i ** 2 for i in l if i % 2 == 0]
# print(res)

l = [22, 33, 44, 55, 77, 88, 200]
res = []
for i in l:
    if i % 2 == 0:
        if i >= 55:
            res.append(100)
        else:
            res.append(i ** 2)
print(res)

res = [i ** 2 if i < 55 else 100 for i in l if i % 2 == 0]
# res = [i ** 2 if i < 55 else 100 for i in l if i % 2 == 0]
print(res)

# salary = [[60, 80, 70], [99, 102, 122]]
workers = 6
months = 3
salary = [rd.choices(range(60, 151, 56), k=months) for _ in range(workers)]
# for w in range(workers):
#     salary.append(rd.choices(range(60, 151, 56), k=months))
#     for m in range(months):
#         salary[w].append(rd.randint(60, 150))
# print(salary)
print(f'{chr(2926)}{'-' * 10}{chr(2930)}{'-' * 22}{chr(2930)}{'-' * 7}{chr(2930)}')
print(f'{chr(2930)} Работники {chr(2930)} ', end='')
for i in range(months):
    print(f'{i + 1} мес.', end=chr(2930) + ' ')
print(f'{' Итого'} {chr(2930)}')
print(f'{chr(2926)}{'-' * 10}{chr(2930)}{'-' * 22}{chr(2930)}{'-' * 7}{chr(2930)}')

itog = [0] * months
for k, i in enumerate(salary):
    print(f'{chr(2930)}  {k+1} сотр.  ', end=chr(2930) + ' ')
    for n, j in enumerate(i):
        itog[n] += j
        print(f'{j:4}  ', end=chr(2930) + ' ')
    print(f'{sum(i):6}{chr(2930)}')

print(f'{chr(2930)}   Итого   {chr(2930)} ', end='')
for i in itog:
    print(f'{i:5} ', end=chr(2930))
print(f'  {sum(itog)} {chr(2930)}')



# for i in range(2014, 2015):
#     print(f'{chr(i)} - {i}')