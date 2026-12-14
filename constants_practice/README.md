# Звіт до роботи
## Тема: Дослідження вбудованих констант Python (відпрацювання 20.10.2026)
### Мета роботи: перевірити в консолі та Jupyter Notebook значення й типи вбудованих констант `True`, `False`, `None`, `Ellipsis`, `__debug__` та `NotImplemented`, оформити звіт в окремій папці.

---
### Виконання роботи
* Результати виконання завдання:
  1. Створено окрему папку `constants_practice` зі скриптом [constants_practice.py](./constants_practice.py) та блокнотом [constants_practice.ipynb](./constants_practice.ipynb).
  2. За допомогою функції `type()` виведено точні класи для всіх ключових вбудованих констант глобального простору імен.
  3. Додатково продемонстровано поведінку функції без `return` (`None`), зв'язок `bool` з `int` та еквівалентність `...` і `Ellipsis`.
  4. Скріншот виконання програми:

     ![Результат запуску constants_practice.py](./pictures/constants_run.png "Скріншот виконання constants_practice.py")

* Код програми (`constants_practice.py`):
```python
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
```

* Результат виконання в консолі:
```text
=== Значення та типи вбудованих констант ===
True            | значення: True            | тип: <class 'bool'>
False           | значення: False           | тип: <class 'bool'>
None            | значення: None            | тип: <class 'NoneType'>
Ellipsis        | значення: Ellipsis        | тип: <class 'ellipsis'>
__debug__       | значення: True            | тип: <class 'bool'>
NotImplemented  | значення: NotImplemented  | тип: <class 'NotImplementedType'>

=== Практичні перевірки ===
Функція без return повертає: None | чи is None: True
Підтип bool -> int: True + False = 1 | isinstance(True, int): True
Скорочений літерал ... тотожний Ellipsis: True
```

---
### Висновок:
- :question: Що зроблено в роботі: створено скрипт `constants_practice.py` і ноутбук `constants_practice.ipynb`, перевірено значення та типи шести системних констант Python.
- :question: Чи досягнуто мети роботи: так, усі типи й особливості поведінки констант перевірено на практиці.
- :question: Які нові знання отримано: закріплено, що `bool` є підкласом `int`, `None` має окремий тип `NoneType`, `Ellipsis` записується як `...`, а `__debug__` дорівнює `True` без прапорця оптимізації `-O`.
- :question: Чи вдалось відповісти на всі питання задані в ході роботи: так, кожну категорію констант протестовано в коді.
- :question: Чи вдалося виконати всі завдання: так, виконано і текстовий скрипт, і комірки блокнота.
- :question: Чи виникли складності у виконанні завдання: складнощів не виникло.
- :question: Чи подобається такий формат здачі роботи (Feedback): так, зручно структурувати окрему тему у власній директорії з реальним виводом.
- :question: Побажання для покращення (Suggestions): додавати короткий запуск `python3 -O` для наочної демонстрації зміни `__debug__` на `False`.
