# 07. Исключения и работа с файлами
# Запуск: python 07_exceptions_files.py

# try/except ловит ошибку и не даёт программе упасть
try:
    number = int("не число")
except ValueError:
    print("Ошибка: эту строку нельзя превратить в число")

# У разных ошибок разные типы; as error сохраняет текст ошибки
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Поймали деление на ноль:", error)
finally:
    print("Блок finally выполняется всегда")

# Собственное исключение создаётся оператором raise
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Недостаточно средств на счёте")
    return balance - amount

try:
    withdraw(100, 150)
except ValueError as error:
    print("\nБанкомат:", error)

# --- Файлы ---
filename = "example.txt"

# with закрывает файл автоматически, даже если внутри произошла ошибка
with open(filename, "w", encoding="utf-8") as file:
    file.write("Первая строка\n")
    file.write("Вторая строка\n")

print("\nЧитаем файл обратно:")
with open(filename, encoding="utf-8") as file:
    for line in file:
        print("  ", line.strip())

# Убираем за собой, чтобы не оставлять мусор
import os
os.remove(filename)
print("Файл", filename, "удалён")

# Правило: перехватывайте только те ошибки, которые умеете обработать.
# "except:" без типа ловит вообще всё и часто скрывает настоящую причину.
