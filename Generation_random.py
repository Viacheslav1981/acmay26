import random as rd
from string import ascii_letters

from списки_2 import names

nums = [22, 33, 44, 55, 66, 77 ,88, 99]
names = ['Dasha', 'Sasha', 'Glasha', 'Masha', 'Andre']

print('rd - ', rd.random())
print('Uniform - ', rd.uniform(0, 1))
print('Uniform - ', rd.uniform(10, 21))
print('Uniform - ', rd.uniform(-10, -21))

print('RandInt - ', rd.randint(1, 10))
print('RandRange - ', rd.randrange(1, 100, 2))

print('Choice - ', rd.choice(nums))
print('Choice - ', rd.choice(range(1, 11, 2)))
print('Choice - ', rd.choice(names))

print('Choices - ', rd.choices(nums, k=20))
print('Sample - ', rd.sample(nums, 4))
print(ascii_letters)
# password = rd.choices(ascii_letters, k = 8)
password = rd.sample(ascii_letters, 8)
print(''.join(password))


