s = ' ЗдравстВуйте, гоСти! '
s1 = '12345'

print(s.islower())
print(s.isupper())
print(s.isalpha())
print(s.isdigit())
print(s.isnumeric())
print(s.isalnum())
print(s.startswith('Зд'))
print(s.endswith('Зд'))

# print(s.lower())
# print(s.upper())
# # s = s.upper()
# print(s.capitalize())
print(s.title())
# print(s.rjust(40))
# print(s.ljust(40))
# print(s.center(40))
# print(s.strip())
# print(s.lstrip())
# print(s.rstrip())
# print(s)
# print(s.strip('! З'))
print(s.index('т', 12, 19))
print(s.replace('т', 'Т'))
res = s.replace(',', '')
print(res)

# ls = s.split(',')
ls = s.split('т')
print(ls)

print(ls[1])

print(s.find('т', 12, 18))

# name = 'Andrey'
# symbol = input('Введите символ: ')
# ind = name.find(symbol)
# if ind != -1:
#     print(f'есть буква {symbol} в этом слове! index {ind}')
# else:
#     print(None)

print(s.replace('т', 'Т'))  # O(n) - линейная
print(s.replace(',', ''))
print(s.replace('т', 'Т').replace('-', ''))
res = s.replace(',', '')
print(res)
print(type(res))
ls = s.split(' ')
print(ls)
print(' '.join(ls))

# print(ls[1].split())
#
# sl =[ls[0]] + ls[1].split()
# print(sl)
# print(', '.join(sl))


