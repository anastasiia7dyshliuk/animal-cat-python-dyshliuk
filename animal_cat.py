class Animal:
    """Базовий клас: описує загальну поведінку тварини."""

    def sound(self):
        return "Звук тварини"


class Cat(Animal):
    """Похідний клас: успадковує Animal і перевизначає метод sound()."""

    def sound(self):
        return "Няв"


if __name__ == "__main__":
    animal = Animal()
    cat = Cat()

    print(animal.sound())  # Звук тварини
    print(cat.sound())     # Няв
