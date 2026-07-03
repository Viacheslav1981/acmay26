# file = open('text.txt', 'r', encoding='utf-8')
# s = file.read(10)
# print(s)
# s = file.read(10)
# print(s)
# s = file.read()
# s = file.readline()
# print(s)

# s = file.readlines()
# print(s)
#
#
# file.close()

# for i in open('text.txt', 'r', encoding='utf-8'):
#     print(i.strip())

with open('text.txt', 'r', encoding='utf-8') as file:
    s = file.read().title()
    ls = s.split()


ls.sort()
print(ls)
with open('text1.txt', 'a', encoding='utf-8') as file:
    for k, i in enumerate(ls, 1):
        file.write(f'{k}. {i}\n')
