# Завдання на відпрацювання 20.10.2026: вбудовані константи Python
# Студент: Довгун Маркіян, група КН-31


def empty_action():
    pass


builtin_items = [
    ("True", True),
    ("False", False),
    ("None", None),
    ("Ellipsis", Ellipsis),
    ("__debug__", __debug__),
    ("NotImplemented", NotImplemented),
]

print("=== Значення та типи вбудованих констант ===")
for label, obj in builtin_items:
    print(f"{label:<15} | значення: {str(obj):<15} | тип: {type(obj)}")

print("\n=== Практичні перевірки ===")
print("Функція без return повертає:", empty_action(), "| чи is None:", empty_action() is None)
print("Підтип bool -> int: True + False =", True + False, "| isinstance(True, int):", isinstance(True, int))
print("Скорочений літерал ... тотожний Ellipsis:", (... is Ellipsis))
