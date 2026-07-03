"""
123
"""

# n = 123
# sn = str(n)
# sm = 0
# for s in sn:
#     sm += int(s)
# print(sm)

# prod = input('Заберите продукт: ')
# refr = ''
# count = 0
# while prod.lower() != 'stop':
#     refr += prod + ' '
#     count += 1
#     prod = input('Заберите продукт: ')
# res = refr.split()
# for product in res:
#     print(product)

n = int(input('> '))
nn = n
sm = 0
count = 0
while n > 0:
    rem = n % 10
    sm += rem
    count += 1
    n = n // 10
print(f'in number {nn} {count} summ {sm}')