import random as rd
from string import ascii_letters

t1 = (3, 88, 23)
t2 = (43, 12)
tt = (t1, t2)

k = 100

"""
((3, 88, 100), (43, 100))
"""

ls = []
for i in tt:
    # print(i)
    l = list(i)
    l[-1] = k
    ls.append(tuple(l))
print(ls)
tt = tuple(ls)
print(tt)