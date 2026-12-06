# 06. Строки
# Запуск: python 06_strings.py

text = "  Python - это просто!  "
print(repr(text))              # repr показывает строку "как есть", с пробелами

print(text.strip())            # убрать пробелы по краям
print(text.strip().upper())    # ВСЁ В ВЕРХНЕМ РЕГИСТРЕ
print(text.strip().lower())    # всё в нижнем регистре

sentence = "я учу python и мне нравится"
print("\n" + sentence.title())       # Каждое Слово С Заглавной
print(sentence.capitalize())         # Только первая буква предложения
print(sentence.replace("python", "Python"))

words = sentence.split()             # разбить по пробелам
print("\nСлова:", words)
print("Обратно:", " | ".join(words))  # склеить через разделитель

# Индексы и срезы работают так же, как у списков
word = "программирование"
print("\nПервая буква:", word[0])
print("Последняя буква:", word[-1])
print("Первые 10 символов:", word[:10])
print("Перевёрнутая строка:", word[::-1])

# Полезные проверки
print("\n'123'.isdigit():", "123".isdigit())
print("'abc'.isalpha():", "abc".isalpha())
print("'abc123'.isalnum():", "abc123".isalnum())
print("'Python'.startswith('Py'):", "Python".startswith("Py"))

# Форматирование чисел в f-строках
price = 1234.5
print(f"\nЦена: {price:.2f} руб.")      # 2 знака после запятой
print(f"Цена: {price:>10.2f} руб.")     # выравнивание по правому краю
print(f"Готово: {0.87:.0%}")            # проценты

# Строки неизменяемы: replace() возвращает новую строку,
# а исходная остаётся прежней.
fixed = sentence.replace("python", "Python")
print("\nИсходная строка не изменилась:", sentence)
print("Новая строка:", fixed)
