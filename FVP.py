from functools import reduce


def power(n):
    return n ** 2


lst = [22, 33, 44, 55]
lss = [2, 3, 4, 5]
# res = list(map(str, lst))
res = list(map(power, lst))  # map как функция высшего порядка
res1 = [power(i) for i in lst]
res = list(map(lambda n: n ** 2, lst))
# print(next(res))
res = list(map(lambda n, m: n - m, lst, lss))
res = list(map(lambda n, m: n > m, lst, lss))
print(res)
print(res1)

res3 = list(filter(lambda n: n % 2 == 0, lst))
print(res3)


def conc(x, y):
    print('X - ', x)
    print('Y - ', y)
    print('X + Y', str(x) + str(y))
    return str(x) + str(y)

city = ['У', 'ф', 'а', '-', 4, 5]
# print(' '.join(city)) no!
# res4 = reduce(lambda x, y: str(x) + str(y), city)
res4 = reduce(conc, city)
print(res4)
