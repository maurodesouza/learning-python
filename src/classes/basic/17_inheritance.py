"""Class 17: Inheritance.

A subclass reuses and extends its parent: `super()`, overriding, multiple
inheritance with the MRO, and abstract base classes with `abc`.
"""

from abc import ABC, abstractmethod


class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return "..."

    def introduce(self) -> str:
        # `self.speak()` calls the SUBCLASS version when there is one (polymorphism).
        return f"I am {self.name} and I say {self.speak()}"


class Cat(Animal):
    # Overriding: same method name, new behaviour.
    def speak(self) -> str:
        return "meow"


class Lion(Cat):
    def __init__(self, name: str, pride: str) -> None:
        # `super()` gives access to the parent implementation.
        super().__init__(name)
        self.pride = pride

    def speak(self) -> str:
        # Extend instead of replacing.
        return super().speak().upper() + "!"


# Multiple inheritance and the MRO (Method Resolution Order)
class Base:
    def hello(self) -> list[str]:
        return ["Base"]


class Left(Base):
    def hello(self) -> list[str]:
        # `super()` means "next class in the MRO", not "my parent"!
        return ["Left"] + super().hello()


class Right(Base):
    def hello(self) -> list[str]:
        return ["Right"] + super().hello()


class Child(Left, Right):
    def hello(self) -> list[str]:
        return ["Child"] + super().hello()


# Mixins: small classes that add one capability, combined through multiple inheritance.
class JsonMixin:
    def to_json(self) -> str:
        import json

        return json.dumps(self.__dict__, sort_keys=True)


class User(JsonMixin, Animal):
    pass


# Abstract base classes: define a contract that subclasses must fulfil.
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    # Concrete methods can use the abstract ones.
    def describe(self) -> str:
        return f"{type(self).__name__} with area {self.area():.2f}"


class Square(Shape):
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side**2


class Incomplete(Shape):
    pass  # forgot to implement `area`


def run() -> None:
    print("Executing: overriding and super()\n")

    assert Animal("thing").introduce() == "I am thing and I say ..."
    assert Cat("Tom").introduce() == "I am Tom and I say meow"

    simba = Lion("Simba", "Pride Rock")
    assert simba.speak() == "MEOW!"
    assert simba.name == "Simba" and simba.pride == "Pride Rock"

    print("Executing: isinstance and issubclass\n")

    # An instance of a subclass IS an instance of every ancestor.
    assert isinstance(simba, Lion) and isinstance(simba, Cat) and isinstance(simba, Animal)
    assert not isinstance(Cat("x"), Lion)
    assert issubclass(Lion, Animal)

    # Every class ultimately inherits from `object`.
    assert issubclass(Animal, object)
    assert Animal.__bases__ == (object,)
    assert Lion.__bases__ == (Cat,)

    print("Executing: multiple inheritance and MRO\n")

    # The MRO is the order Python searches for attributes (C3 linearisation):
    # the class itself, then parents left to right, each base only once, `object` last.
    assert Child.__mro__ == (Child, Left, Right, Base, object)
    assert [cls.__name__ for cls in Child.mro()] == ["Child", "Left", "Right", "Base", "object"]

    # Following super() through the MRO, Base.hello runs only once (the "diamond").
    assert Child().hello() == ["Child", "Left", "Right", "Base"]

    # Mixin in action.
    user = User("Ana")
    assert user.to_json() == '{"name": "Ana"}'
    assert user.introduce() == "I am Ana and I say ..."

    print("Executing: abstract base classes\n")

    square = Square(3)
    assert square.area() == 9
    assert square.describe() == "Square with area 9.00"
    assert isinstance(square, Shape)

    # An ABC with abstract methods cannot be instantiated...
    try:
        Shape()  # type: ignore[abstract]
        raise AssertionError("Shape() should have raised")
    except TypeError as error:
        assert "abstract" in str(error)

    # ...and neither can a subclass that didn't implement every abstract method.
    try:
        Incomplete()  # type: ignore[abstract]
        raise AssertionError("Incomplete() should have raised")
    except TypeError as error:
        assert "area" in str(error)

    assert Incomplete.__abstractmethods__ == frozenset({"area"})

    print("Executing: virtual subclasses\n")

    # `register` declares a class as a subclass of an ABC without inheriting from it.
    class Circle:
        def area(self) -> float:
            return 3.14

    Shape.register(Circle)
    assert isinstance(Circle(), Shape)
    assert Shape not in Circle.__mro__  # it didn't inherit any method
    assert not hasattr(Circle(), "describe")
