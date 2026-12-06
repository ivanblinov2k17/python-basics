# 09. Мини-проект: журнал оценок
# Объединяет списки, словари, функции, циклы и условия.
# Запуск: python 09_mini_project.py

students = [
    {"name": "Алиса", "grades": [5, 4, 5, 3]},
    {"name": "Борис", "grades": [3, 4, 3]},
    {"name": "Вера", "grades": [5, 5, 5, 5, 5]},
]


def average(grades):
    """Средний балл списка оценок."""
    return sum(grades) / len(grades)


def format_grades(grades):
    """Оценки в виде '5, 4, 5, 3'."""
    return ", ".join(str(grade) for grade in grades)


print("ЖУРНАЛ ОЦЕНОК")
print("-" * 40)

total = 0.0
for student in students:
    avg = average(student["grades"])
    total += avg
    print(f"{student['name']}: {format_grades(student['grades'])}"
          f" -> средний балл {avg:.2f}")

# max() с ключом: сравниваем студентов по среднему баллу
best = max(students, key=lambda s: average(s["grades"]))
class_average = total / len(students)

print("-" * 40)
print(f"Лучший результат: {best['name']} ({average(best['grades']):.2f})")
print(f"Средний балл класса: {class_average:.2f}")

# Списковое включение: только имена
names = [student["name"] for student in students]
print(f"Всего учеников: {len(students)} - {', '.join(names)}")

# Отличники: у кого все оценки 5
excellent = [s["name"] for s in students if all(g == 5 for g in s["grades"])]
print("Отличники:", ", ".join(excellent) if excellent else "нет")
