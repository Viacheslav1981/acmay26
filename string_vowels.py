st = input('Введите строку: ')

vowels = "аеёиоуыэюя"
consonants = "бвгджзйклмнпрстфхцчшщ"

text = st.lower()

count_vowels = 0
count_cons = 0
count_digits = 0

for i in text:
    if i in vowels:
        count_vowels += 1
    if i in consonants:
        count_cons += 1
    if i.isdigit():
        count_digits += 1

print(f'гласных - {count_vowels} согласных - {count_cons} цифр - {count_digits}')

max_char = max(text, key=text.count)
print(f"Самый частый символ: '{max_char}' (встречается {text.count(max_char)} раз)")


max_count = 0
for ch in text:
    count = text.count(ch)
    if count > max_count:
        max_count = count
        max_char = ch

print(f"Самый частый символ: '{max_char}' (встречается {max_count} раз)")
