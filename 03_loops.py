# 03. Циклы: for и while
# Запуск: python 03_loops.py

# range(n) выдаёт числа 0, 1, ..., n-1
print("Числа от 0 до 4:")
for i in range(5):
    print(i, end=" ")
print()

# range(start, stop, step) - начало, конец (не включая), шаг
print("Нечётные от 1 до 10:", list(range(1, 11, 2)))

# Цикл по строке идёт посимвольно
print("\nБуквы слова 'кот':")
for letter in "кот":
    print(letter)

# enumerate нумерует элементы, начиная с указанного числа
fruits = ["яблоко", "банан", "груша"]
print("\nФрукты:")
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# while работает, пока условие истинно.
# Не забудьте менять переменную условия, иначе цикл будет бесконечным.
print("\nОбратный отсчёт:")
count = 3
while count > 0:
    print("Осталось:", count)
    count -= 1        # то же самое, что count = count - 1
print("Пуск!")

# break прерывает цикл, continue пропускает шаг
print("\nНечётные числа, но не больше 7:")
for n in range(1, 11):
    if n % 2 == 0:
        continue      # чётные пропускаем
    if n > 7:
        break         # дальше не идём
    print(n, end=" ")
print()

# Практика: сумма чисел от 1 до 100
total = 0
for n in range(1, 101):
    total += n
print("\nСумма чисел от 1 до 100 =", total)

# Цикл по словарю: метод items() даёт пары "ключ - значение"
prices = {"хлеб": 50, "молоко": 80, "сыр": 300}
print("\nЦены:")
for product, price in prices.items():
    print(f"  {product}: {price} руб.")
