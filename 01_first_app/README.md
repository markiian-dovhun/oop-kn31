# Звіт до роботи
## Тема: Вступні заняття: налаштування середовища, початок роботи з Python та Markdown
### Мета роботи: налаштувати середовище роботи у VS Code, створити репозиторій GitHub та інтеграцію з ним, написати першу програму на Python і оформити звіт у Markdown.

---
### Виконання роботи
* Результати виконання завдання:
  1. У межах виділеної папки `01_first_app` створено Python-скрипт [my_first_app.py](./my_first_app.py) та інтерактивний блокнот [my_first_app.ipynb](./my_first_app.ipynb).
  2. Налаштовано запуск скрипта через інтерпретатор Python 3 і виконання комірок у Jupyter Notebook із додаванням Markdown-заголовків.
  3. Програма вивела в консоль ім'я студента, поточну дату й час запуску та місто.
  4. Скріншот виконання програми:

     ![Результат запуску my_first_app.py](./pictures/first_app_run.png "Скріншот виконання my_first_app.py")

* Вставлений код програми (`my_first_app.py`):
```python
from datetime import datetime

name = "Markiian"
location = "Ternopil"

print(f"{name} start programming at {datetime.now()}. {location} is the best city!")
```

* Результат виконання програми:
```text
Markiian start programming at 2026-12-14 12:10:40.552778. Ternopil is the best city!
```

* Додатковий приклад від AI (та результат запуску в Notebook):
```python
modules = ["Git & Markdown", "Python Basics", "OOP Classes"]
print("План вивчення Python для Маркіяна:")
for index, topic in enumerate(modules, start=1):
    print(f"  {index}. {topic}")
```
Вивід:
```text
План вивчення Python для Маркіяна:
  1. Git & Markdown
  2. Python Basics
  3. OOP Classes
```

---
### Висновок:
- :question: Що зроблено в роботі: створено перший Python-скрипт `my_first_app.py`, інтерактивний блокнот `my_first_app.ipynb` із заголовками Markdown та оформлено звіт у папці `01_first_app`.
- :question: Чи досягнуто мети роботи: так, середовище підготовлено, запущено обидва формати коду `.py` і `.ipynb`, перевірено приклади від AI.
- :question: Які нові знання отримано: опановано роботу з модулем `datetime`, форматованими рядками `f-string`, базовою розміткою Markdown і комірками Jupyter Notebook.
- :question: Чи вдалось відповісти на всі питання задані в ході роботи: так, перевірено всі способи запуску й збереження результатів у репозиторії.
- :question: Чи вдалося виконати всі завдання: так, виконано базовий скрипт, блокнот і приклад від AI.
- :question: Чи виникли складності у виконанні завдання: складнощів не виникло, код виконався без помилок.
- :question: Чи подобається такий формат здачі роботи (Feedback): так, поєднання скрипта, ноутбука та Markdown-звіту зручне для перевірки на GitHub.
- :question: Побажання для покращення (Suggestions): додавати коротку пам'ятку щодо вибору Python-ядра у VS Code для `.ipynb`.
