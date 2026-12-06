# 05. Функции
# Запуск: python 05_functions.py

def greet(name="друг"):
    """Возвращает приветствие. name - параметр со значением по умолчанию."""
    return f"Привет, {name}!"

print(greet())            # аргумент не передан - сработает значение по умолчанию
print(greet("Алиса"))


def rectangle_area(width, height):
    return width * height

print("\nПлощадь 3x4:", rectangle_area(3, 4))
print("Площадь 5x2:", rectangle_area(width=5, height=2))   # именованные аргументы


def min_max(values):
    """Возвращает сразу два значения (на самом деле кортеж)."""
    return min(values), max(values)

low, high = min_max([5, 2, 9, 1])
print(f"\nmin={low}, max={high}")


def total(*numbers):
    """*args собирает любое число позиционных аргументов в кортеж."""
    return sum(numbers)

print("Сумма:", total(1, 2, 3, 4))


def profile(**fields):
    """**kwargs собирает именованные аргументы в словарь."""
    for key, value in fields.items():
        print(f"  {key} = {value}")

print("\nПрофиль:")
profile(name="Иван", age=20, city="Казань")

# Лямбда - короткая функция без имени
double = lambda n: n * 2
print("\nУдвоенное 21:", double(21))


def factorial(n):
    """Рекурсия: функция вызывает саму себя."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))

# Важно: переменные внутри функции - локальные.
# Снаружи они не видны, а глобальные лучше не менять без нужды.
counter = 0

def increment():
    local_counter = counter + 1   # читать глобальную переменную можно
    return local_counter

print("increment() =", increment(), ", снаружи counter =", counter)
