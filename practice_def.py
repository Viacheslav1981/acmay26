"""

"""

lst = [2, 4, 7, 8, 9, 4]


def process_list(lst):
    if not isinstance(lst, list):
        print("incorrect data ")

    new_list = [x ** 2 if x % 2 == 0 else x ** 3 for x in lst]
    new_ls = list(map(lambda x: x**2 if x % 2 == 0 else x**3, lst))

    # for x in lst:
    #     if x % 2 == 0:
    #         new_list.append(x ** 2)
    #     else:
    #         new_list.append(x ** 3)
    return new_ls


print(process_list(lst))
