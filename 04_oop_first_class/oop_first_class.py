from pathlib import Path


class MyName:
    """Клас для керування іменами користувачів і базових елементів ООП."""

    total_names = 0

    def __init__(self, name=None) -> None:
        """Ініціалізує об'єкт, приводить ім'я до великої літери та перевіряє символи."""
        if name is None:
            self.name = self.anonymous_user().name
        else:
            if not isinstance(name, str) or not name.isalpha():
                raise ValueError("Ім'я може містити лише літери!")
            self.name = name.capitalize()

        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає представлення користувача."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає email користувача зі стандартним доменом."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає повний запис користувача у форматі User #<id>: <name> (<email>)."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.lviv.ua") -> str:
        """Формує поштову адресу з можливістю змінити частину після @."""
        return f"{self.name.lower()}@{domain}"

    def name_length(self) -> int:
        """Повертає кількість літер в імені через len()."""
        return len(self.name)

    @classmethod
    def anonymous_user(cls):
        """Створює об'єкт для порожнього імені Anonymous."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message: str = "Hello to everyone!") -> str:
        """Виводить привітальне повідомлення."""
        return f"You say: {message}"

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Дописує рядок із інформацією про користувача у файл."""
        target_file = Path(__file__).resolve().parent / filename
        with target_file.open("a", encoding="utf-8") as handle:
            handle.write(self.full_name + "\n")


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    names = ("Bohdan", "Marta", "markiian", None)
    all_names = {raw: MyName(raw) for raw in names}

    output_file = Path(__file__).resolve().parent / "users.txt"
    if output_file.exists():
        output_file.unlink()

    for raw, me in all_names.items():
        print(f"{'>*<' * 14}")
        print(f"Об'єкт: {me}")
        print(f"Ім'я та ID: {me.name} / {me.my_id}")
        print(f"Кількість букв в імені: {me.name_length()}")
        print(f"whoami: {me.whoami}")
        print(f"full_name: {me.full_name}")
        print(f"Власний домен: {me.create_email('lpnu.ua')}")
        print(f"Привітання: {me.say_hello('Привіт від Маркіяна з КН-31!')}")
        print(f"total_names класу / об'єкта: {MyName.total_names} / {me.total_names}")
        me.save_to_file()
        print(f"{'<*>' * 14}")

    print(f"Імен у кортежі names: {len(names)}, але створено об'єктів (__init__): {MyName.total_names}")

    try:
        MyName("Markiian2026")
    except ValueError as err:
        print(f"Перехоплено помилку валідації: {err}")
