s = 'ЗдравстВуйте, гоСти! '
res = s[:12]
res = s[1:12]
res = s[1:12:2]
res = s[::2]
res = s[:]
res = s[:]

print(res)

s1 = 'казк'
# s1 = input('введите слово ')
if s1 == s1[::-1]:
    print('палиндром')
else:
    print('нифига')
print()

s1 = 'aaa bbb ccc ddd '
s2 = '111 222 333 444 '

res = ''
# res = s1[:4] + s2[:4]
for i in range(0, len(s1), 4):
    res += s1[i:i + 4] + s2[i:i + 4]
print(res)
print(ord('F'))
print(chr(70))

s1 = input('введите слово ')
res = 'палиндром' if s1.casefold() == s1[::-1].casefold() else 'нифига'
print(res)

print('Vasya' + chr(32) + 'Olga')


s = '-14x^2+x-3=0'
# d = b^2 - 4ac
ind = s.find('x')
if ind == 0 and s[0] != '-':
    a = 1
elif s[0] == '-' and s[1] == 'x':
    a = -1
else:
    a = int(s[:ind])
print(a)
# ind1 = s.find('x', ind + 1)
s = s[ind+3:]
ind = s.find('x')
if ind == 0 and s[0] != '-' or ind == 1 and s[0] == '+':
    b = 1
elif s[0] == '-' and s[1] == 'x':
    b = -1
else:
    b = int(s[:ind])
print(b)


