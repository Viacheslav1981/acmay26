"""list - упорядоченный набор объектов"""
import copy

"""    0   1   2   3   4    """
ls = [22, 33, 44, 55, 99]
"""   -5  -4  -3  -2  -1  """

print(ls[4])
print(ls[-1])
print(id(ls))
# l1 = ls[:]
l1 = ls.copy()
print(id(l1))
ls[1] = 333
print(ls)
print(l1)
# l = [2, '3', [22, 23]]
# # l1 = l.copy()
# l1 = copy.deepcopy(l)
# l[0] = 200
# l[-1][0] = 220
# print(l)
# print(l1)
print(ls[:3])
ls[1] = 33
print(ls[1:])
ls = [22, 33, 44, 55, 99]
print(ls[2:])
print(ls[2::-1])
print(ls[4::-1])

ls[1:3] = 200, 300   #в 1:3 стоп не входит в диапазон
print(ls)

ls[1:3] = 33, 44   #в 1:3 стоп не входит в диапазон
print(ls)

ls.append(100)
ls.insert(0, 200)
print(ls)
ls.extend([1, 2])
print(ls)
ls.append([2, 3])
print(ls)
ls += [7,8]
print(ls)
n = ls.pop()
print(ls)
n = ls.pop(3)
print(ls)
ls.remove(7)
print(ls)

# while 100 in ls:
#    # ls.remove(100)
# print(ls)

print(ls.append(100))
ls.append(100)
print(ls)
print(ls.index(100))
print(ls.index(100, 6))
ls.pop(0)
print(ls)
print(ls.count(100))
ls.reverse()
#ls.sort()
ls.pop(2)
ls.sort()
ls.reverse()
ls.reverse()
ls.sort(reverse=True)
print(ls)
