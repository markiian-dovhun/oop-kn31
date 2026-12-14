from pathlib import Path
import keyword
from random import randint

# 1. Базові типи даних: str, int, float, list, dict, tuple, set
course_name = "Об'єктно-орієнтоване програмування"
grade_target = 5
hours_week = 4.5
topics = ["Типи даних", "Цикли", "Функції", "Класи"]
student_card = {"name": "Маркіян Довгун", "group": "КН-31", "course": course_name}
coordinates = (49.8397, 24.0297)
unique_ports = {22, 80, 443, 80}

print("=== 1. Типи даних ===")
print("str / int / float:", course_name, "|", grade_target, "|", hours_week)
print("list:", topics)
print("dict:", student_card)
print("tuple:", coordinates)
print("set (без дублікатів):", unique_ports)

# 2. Вбудовані константи та зарезервовані слова Python
print("\n=== 2. Константи та зарезервовані слова ===")
print(f"Вбудовані константи: {True}, {False}, {None}")
print(f"Кількість ключових слів Python: {len(keyword.kwlist)}; перші 10: {keyword.kwlist[:10]}")

# 3. Вбудовані функції
print("\n=== 3. Вбудовані функції ===")
sample_values = [-18.4, 7.2, 18.4, -3.5]
print("abs(-18.4) == abs(18.4):", abs(-18.4) == abs(18.4))
print("max:", max(sample_values), "| sum:", sum(sample_values), "| round(hours, 0):", round(hours_week))

# 4. Цикли (for та while)
print("\n=== 4. Цикли ===")
for idx, topic in enumerate(topics, start=1):
    print(f"Тема #{idx}: {topic}")
else:
    print("Перебір списку тем завершено.")

countdown = 3
while countdown > 0:
    print("Відлік запуску:", countdown)
    countdown -= 1

# 5. Розгалуження
print("\n=== 5. Розгалуження ===")
score = randint(60, 100)
grade_text = "Відмінно" if score >= 90 else ("Добре" if score >= 75 else "Задовільно")
print(f"Згенерований бал: {score} -> оцінка: {grade_text}")

# 6. Обробка винятків try -> except -> finally
print("\n=== 6. Конструкція try / except / finally ===")
divisor = 0
try:
    result = 100 / divisor
    print("Результат ділення:", result)
except ZeroDivisionError as err:
    print("Перехоплено помилку ділення:", err)
finally:
    print("Блок finally виконався для завершення операції.")

# 7. Контекстний менеджер with
print("\n=== 7. Контекстний менеджер with ===")
note_path = Path(__file__).resolve().parent / "sample_note.txt"
note_path.write_text("Рядок 1: Робота з контекстним менеджером\nРядок 2: Автоматичне закриття файлу\n", encoding="utf-8")
with note_path.open("r", encoding="utf-8") as file_handle:
    for line_no, text_line in enumerate(file_handle, start=1):
        print(f"Файл [{line_no}]: {text_line.strip()}")

# 8. Лямбда-функції
print("\n=== 8. Лямбда-функції ===")


def make_pair(author: str, points: int):
    return author, points


format_result = lambda student, pts: f"Студент {student} набрав {pts} балів"
print("Звичайна функція:", make_pair)
print("Лямбда-функція:", format_result)
print(format_result(*make_pair("Маркіян", 95)))
