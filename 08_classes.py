# 08. Классы: основы объектно-ориентированного программирования
# Запуск: python 08_classes.py

class Animal:
    """Базовый класс животного."""

    # Атрибут класса - общий для всех экземпляров
    kingdom = "Животные"

    def __init__(self, name, sound):
        # __init__ вызывается при создании объекта.
        # self - ссылка на сам объект.
        self.name = name      # атрибут экземпляра
        self.sound = sound

    def speak(self):
        return f"{self.name} говорит: {self.sound}"

    def __str__(self):
        """Что вернёт print(объект)."""
        return f"Animal({self.name})"


class Dog(Animal):
    """Наследник: берёт всё от Animal и добавляет своё."""

    def __init__(self, name):
        super().__init__(name, "Гав!")   # вызов метода родителя

    def fetch(self):
        return f"{self.name} приносит мяч"


cat = Animal("Мурка", "Мяу")
dog = Dog("Шарик")

print(cat.speak())
print(dog.speak())          # метод унаследован от Animal
print(dog.fetch())          # собственный метод Dog
print(cat)                  # сработал __str__
print("dog - это Animal:", isinstance(dog, Animal))
print("Общий атрибут:", Animal.kingdom, "/", dog.kingdom)

# Атрибуты можно менять после создания объекта
cat.name = "Барсик"
print("\nПосле переименования:", cat.speak())

# Список объектов - удобный способ хранить много сущностей
zoo = [Animal("Попугай", "Кар-кар"), Dog("Рекс")]
print("\nВ зоопарке:")
for animal in zoo:
    print(" ", animal.speak())
