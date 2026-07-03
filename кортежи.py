"""
tuple

"""

# tp = (33, 'Vasya', True, [1, 2])


PI = 3.1415926,
print(PI)
print(PI[0])

tp = ('login', 'password')
print(id(tp))
buf = list(tp)
buf[-1] = 'new password'

tp = tuple(buf)
print(tp)
print(id(tp))

tp_sort = sorted(tp, reverse=True)
print(tp_sort)

tp = (33, 'Vasya', True, (1, 2))
print('tp --', tp)
tp1 = tp[:4]
print('tp1===' ,tp1)

for i in tp:
    print(i)
print()