# n = int(input('> '))
# while n != 0:
#     print(n)
#     n = int(input('> '))

n = int(input('> '))
sm = 0
count = 0
while n != 10:
    if n % 2 == 0:
        sm += n
        count += 1
    n = int(input('>>   '))
print(f'Сумма {sm}, кол-во  {count}')

