"""
Напишите программу, которая: Запрашивает у пользователя выбор
 (камень, ножницы, бумага). Случайным образом выбирает вариант для компьютера.
 Определяет победителя (или ничью) и выводит
 результат. Повторяет игру, пока пользователь не введёт "выход".
"""
import random

print(random.randint(0, 2))

choices = ['камень', 'ножницы', 'бумага']

while (True):
    gamer = input('Введите (камень, ножницы, бумага)')
    if gamer == 'выход':
        print("конец игры")
        break
    if gamer not in choices:
        print("выберите корректное значение")
        continue

    computer = random.choice(choices)

    print(f'вы выбрали {gamer}')
    print(f'комп выбрал {computer}')

    if gamer == computer:
        print("ничья")
    elif ((gamer == 'ножницы' and computer == 'бумага')
          or (gamer == 'бумага' and computer == 'камень')
          or (gamer == 'камень' and computer == 'ножницы')):
        print("вы выиграли")
    else:
        print("выиграл комп")
