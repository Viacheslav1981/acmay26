# str1 = ('"Python" - современный язык программирования! Многие начинают изучать'
#        ' "Python"! Мы уже пишем кода на Python')
#
# str1 = str.replace("Python", "Java")
# str1 = str.replace("!", '')
# password = input(str('Enter password: '))
# while (len(password) < 8 or
#        not any(c.isupper() for c in password) or
#        not any(c.isdigit() for c in password)):
#
#     print("Your password wrong")
#     password = input(str('Enter password: '))
# print('Password correct')

while (True):
    password = input(str('Enter password: '))

    has_upper = False
    has_digit = False

    for i in password:
        if i.isupper():
            has_upper = True
        if i.isdigit():
            has_digit = True
    if len(password) >= 8 and has_digit and has_upper:
        print("Password correct")
        break
    else:
        print("Password wrong")



