"""
оформить к н б в виде трех функций
что выбрал юзер
что выбрал ком
кто победил
"""
import random

choices = ['камень', 'ножницы', 'бумага']


def get_user_choice():
    user = input('Введите (камень, ножницы, бумага): ')
    if user == 'выход':
        print('конец игры')
        return 'выход'
    if user not in choices:
        raise ValueError("Такого нет")
        # print('Такого нет')
        # return '0'
    return user


def get_computer_choice():
    return random.choice(choices)


def check_winner(user, computer):
    if user == computer:
        print("ничья")
    elif ((user == 'ножницы' and computer == 'бумага')
          or (user == 'бумага' and computer == 'камень')
          or (user == 'камень' and computer == 'ножницы')):
        print("вы выиграли")
    else:
        print("выиграл комп")

while True:
    try:
        user = get_user_choice()
        if user == 'выход':
            break
        if user == '0':
            continue
        computer = get_computer_choice()
        print(f'вы выбрали {user}')
        print(f'комп выбрал {computer}')
        check_winner(user, computer)

    except Exception as e:
        print("Ошибка Exception", e)
