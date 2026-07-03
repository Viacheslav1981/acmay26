import random
import time


# def summator(z, y):
#     global x
#     x += 10
#     print('x - function - ', x)
#
#
# x = 1000
# summator(10, 20)
# print('module x - ', x)

def is_even(n: int) -> bool:
    return n % 2 == 0


def choice_even(x, y):
    for i in range(x, y + 1):
        if is_even(i):
            print(i, end=' ')


choice_even(100, 140)
print(is_even(4))


def nums(n):
    if n > 1:
        nums(n - 1)
    print(n)


# nums(3)

"""
n! = n * (n-1)!
"""


def fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n - 1)


# print(fact(5))

""" 0 1 1 2 3 5 8 13 21 34 55"""


def fib(n):
    if n < 2:
        return n
    else:
        return fib(n - 1) + fib(n - 2)


print(fib(10))


def name(nm):
    cnt = 0

    def surname(snm):
        nonlocal cnt
        cnt += 1
        print(cnt, nm, snm)

    return surname


# zam = name('mary') # замыкание
# # zam = name('mary')('ivanova') # замыкание
# zam ('ivanova') # замыкание
# zam ('romanova') # замыкание
# zam ('zelenova') # замыкание
#
# zam1 = name('sasha')
# zam1 ('ivanova') # замыкание
# zam1 ('romanova') # замыкание

# Декоратор

def time_run(func):
    def wrap(*args, **kwargs):
        start = time.perf_counter()
        func(*args, **kwargs)
        end = time.perf_counter()
        duration = round(end - start, 2)
        print(f'time duration {func.__name__} - {duration} s')

    return wrap


def decor(func):
    def wrapper():
        print('Before')
        func()
        print('After')

    return wrapper


@time_run
def etalon(n):
    print('START')
    time.sleep(n)


@decor
def proba():
    print('PROBA')


def in_out(func):
    def wrapper(*args, **kwargs):
        print(f'on enter func {func.__name__} - {args}, {kwargs}')
        res = func(*args, **kwargs)
        print(f'on exit {func.__name__} - {res}, {kwargs}')
        return res

    return wrapper


@in_out
def sumr(x, y):
    return x + y

print(__name__)
if __name__ == '__main__':

    # decor(proba)()

    # proba()
    # etalon(3)
    # n, *c, z, d = 1, 2, 3, 4, 5, 6
    # print(n, c, z, d)
    result = sumr(random.randint(10, 10000), random.randint(10, 10000) / 0.35 * 0.56)
    print(result)
