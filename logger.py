from datetime import datetime

count_info = 0
count_errors = 0
count_warnings = 0

dates = []

with open('log.txt', 'r', encoding='utf-8') as file:
    for str in file:
        date_str = str[:10]
        if 'INFO' in str:
            count_info += 1
        if 'ERROR' in str:
            count_errors += 1
        if 'WARNING' in str:
            count_warnings += 1

        date = datetime.strptime(date_str, '%Y-%m-%d')
        dates.append(date)

print(f'самая ранняя дата в логе {min(dates)}')
print(f'самая поздняя дата в логе {max(dates)}')

print(f'Количество ERROR - {count_errors} \n'
      f'Количество INFO - {count_info} \n'
      f'Количество WARNING - {count_warnings}')

# for i in open('log.txt', 'r', encoding='utf-8'):
#     print()
#     if i == 'INFO':
#         count_info += 1
#     if i == 'ERROR':
#         count_errors += 1
#     if i == 'WARNING':
#         count_warnings += 1


# print(s)

date = input('Введите дату рождения в формате DD.MM.YYYY: ')
date_current = datetime.strptime('12.06.2026', '%d.%m.%Y')
date_user = datetime.strptime(date, '%d.%m.%Y')
age = date_current - date_user
years = age.days / 365
print(f' возраст - {int(years)}')

try: birth_date = input("Введите дату вашего рождения в формате (DD.MM.YYYY): ") birth_date = datetime.strptime(birth_date, "%d.%m.%Y") current_date = datetime(2026,6,19)
age = current_date.year - birth_date.year

print(f"Вам {age} лет")

# except Exception as e: print("Error", e)

