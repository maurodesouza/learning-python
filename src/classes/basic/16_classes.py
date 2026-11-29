"""Class 16: Classes.

A class bundles data (attributes) and behaviour (methods). `__init__` sets up
each instance, `self` is the instance, and class attributes are shared.
"""


class Dog:
    # Class attribute: defined in the class body, shared by every instance.
    species = "Canis familiaris"
    count = 0

    def __init__(self, name: str, age: int) -> None:
        # `__init__` runs right after the object is created. `self` is the new instance.
        # Instance attributes: stored on each object separately.
        self.name = name
        self.age = age
        self.tricks: list[str] = []  # a NEW list per instance (see the pitfall below)
        Dog.count += 1

    # Instance method: receives the instance as `self`.
    def bark(self) -> str:
        return f"{self.name} says woof"

    def learn(self, trick: str) -> None:
        self.tricks.append(trick)

    # Class method: receives the CLASS as `cls`. Typical use: alternative constructors.
    @classmethod
    def from_string(cls, text: str) -> "Dog":
        name, age = text.split("-")
        return cls(name, int(age))

    # Static method: receives neither; it's a plain function namespaced in the class.
    @staticmethod
    def human_years(dog_years: int) -> int:
        return dog_years * 7


class BadDog:
    tricks: list[str] = []  # shared by ALL instances: the classic pitfall

    def __init__(self, name: str) -> None:
        self.name = name

    def learn(self, trick: str) -> None:
        self.tricks.append(trick)  # mutates the shared class list


class Temperature:
    def __init__(self, celsius: float) -> None:
        self._celsius = celsius  # leading underscore: "internal, please don't touch"
        self.__secret = "mangled"  # double underscore: name-mangled to _Temperature__secret

    def to_fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32


def run() -> None:
    print("Executing: creating instances\n")

    rex = Dog("Rex", 3)
    bob = Dog("Bob", 5)

    assert rex.name == "Rex" and bob.age == 5
    assert rex.bark() == "Rex says woof"

    # `rex.bark()` is sugar for `Dog.bark(rex)`.
    assert Dog.bark(rex) == rex.bark()

    # Each instance is a different object of the same type.
    assert rex is not bob
    assert isinstance(rex, Dog) and type(rex) is Dog

    print("Executing: instance vs class attributes\n")

    assert rex.species == bob.species == Dog.species
    assert Dog.count >= 2

    # Instance attributes live in the instance `__dict__`, class attributes in the class.
    assert rex.__dict__ == {"name": "Rex", "age": 3, "tricks": []}
    assert "species" not in rex.__dict__ and "species" in Dog.__dict__

    # Assigning through an instance creates an instance attribute that SHADOWS the class one.
    rex.species = "robot"
    assert rex.species == "robot"
    assert bob.species == Dog.species == "Canis familiaris"
    del rex.species  # removing it makes the class attribute visible again
    assert rex.species == "Canis familiaris"

    # Instances are open: you can add attributes at any time (unless `__slots__` is used).
    rex.owner = "Ana"
    assert rex.owner == "Ana"
    assert not hasattr(bob, "owner")
    # bob.owner  # AttributeError: 'Dog' object has no attribute 'owner'

    print("Executing: mutable class attribute pitfall\n")

    rex.learn("sit")
    assert rex.tricks == ["sit"] and bob.tricks == []  # separate lists: created in __init__

    first, second = BadDog("A"), BadDog("B")
    first.learn("roll")
    assert second.tricks == ["roll"]  # surprise: the list lives on the class
    BadDog.tricks.clear()

    print("Executing: classmethod and staticmethod\n")

    luna = Dog.from_string("Luna-2")
    assert isinstance(luna, Dog) and luna.name == "Luna" and luna.age == 2

    # Static methods can be called on the class or on an instance.
    assert Dog.human_years(2) == luna.human_years(2) == 14

    # A classmethod uses `cls`, so subclasses get instances of themselves.
    class Puppy(Dog):
        pass

    assert type(Puppy.from_string("Mini-1")) is Puppy

    print("Executing: 'private' attributes\n")

    temperature = Temperature(100)
    assert temperature.to_fahrenheit() == 212

    # Python has no real private: `_name` is a convention, `__name` is renamed.
    assert temperature._celsius == 100
    # temperature.__secret  # AttributeError: 'Temperature' object has no attribute '__secret'
    assert temperature._Temperature__secret == "mangled"

    print("Executing: functions are attributes too\n")

    # Methods are just functions stored in the class; accessed through an instance they are "bound".
    bound = rex.bark
    assert bound() == "Rex says woof"
    assert bound.__self__ is rex
    assert bound.__func__ is Dog.bark
