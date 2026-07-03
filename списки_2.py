"""
list
"""
people = [['Mary', 26], ['Frol', 26], ['Alex', 36]]
people.sort(key=lambda x: x[1], reverse=True)
people.sort(key=lambda x: x[1])
# print(people)

nums = [22, 33, 55, 44, 99]
names = ['Mary', 'Berry', 'Terry', 'Dasha', 'Sasha']

## iterat in iundex
for i in range(len(nums)):
    print(i, nums[i], end='   ')
print()

cnt = 0
for n in nums:
    print(cnt, n, end='  ')
    cnt += 1
print()

for n in enumerate(nums):
    print(n, end='  ')
print()

for i in enumerate(nums):
    print(i[0], i[1], end='  ')
print()

for n, m in enumerate(nums):
    print(n, m, end='  ')
print()

for n, name in enumerate(names, 1):
    print(n, name)
print()

for n, name in zip(nums, names):
    print(f'{n} - {name}')

# n, m = 7,
# print(n)
# print(type(n))


print(len(people))
print(len(people[0]))

age = [22, 33, 55, 44, 19]
names = ['Mary', 'Berry', 'Terry', 'Dasha', 'Sasha']
nums = [12, 23, 45, 77, 88]

for a, name, n in zip(age, names, nums):
    print(f'{name} : {a} age, number {n}')

people = [['Mary', 26, 102], ['Frol', 18, 110],
          ['Alex', 19, 200], ['John', 22, 203]]

for p in people:
    print(p)
    for n in p:
        print(n)

print()

s1 = [1,2,3,4]
s2 = s1
s2 = s1[::-1]

s3 = [23, 17, 16]
s4 = s3.sort();
print(s4)



