"""Class 30: Properties and Descriptors.

Attribute access can run code. `@property` turns a method into an attribute,
and descriptors are the general mechanism behind it. `__slots__` fixes the
set of attributes an object may have.
"""


class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius  # goes through the setter below, so it is validated too

    # A read-write property: looks like an attribute, runs a method.
    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    # A read-only, computed property (no setter).
    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32


class Positive:
    """A descriptor: an object stored on the CLASS that controls an attribute.

    Any class attribute that defines __get__ (and optionally __set__ /
    __delete__) is a descriptor. `@property` is just a built-in descriptor.
    """

    # Called when the class is created: we learn our attribute name.
    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name
        self.storage = f"_{name}"

    def __get__(self, instance: object, owner: type) -> "float | Positive":
        if instance is None:  # accessed on the class itself: Product.price
            return self
        return getattr(instance, self.storage)

    def __set__(self, instance: object, value: float) -> None:
        if value <= 0:
            raise ValueError(f"{self.name} must be positive, got {value}")
        setattr(instance, self.storage, value)


class Product:
    # One descriptor class, reused for many attributes: no repeated setters.
    price = Positive()
    quantity = Positive()

    def __init__(self, price: float, quantity: int) -> None:
        self.price = price
        self.quantity = quantity

    @property
    def total(self) -> float:
        return self.price * self.quantity


class PointWithDict:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


class PointWithSlots:
    # No per-instance __dict__: less memory and a fixed set of attributes.
    __slots__ = ("x", "y")

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


def run() -> None:
    print("Executing: @property\n")

    t = Temperature(25)
    assert t.celsius == 25
    assert t.fahrenheit == 77.0  # computed on every access, no parentheses

    t.celsius = 100              # runs the setter
    assert t.fahrenheit == 212.0

    try:
        t.celsius = -300
        raise AssertionError("unreachable")
    except ValueError as error:
        assert str(error) == "below absolute zero"
    assert t.celsius == 100      # the invalid value was never stored

    try:
        t.fahrenheit = 0  # type: ignore[misc]  # no setter -> read-only
        raise AssertionError("unreachable")
    except AttributeError:
        pass

    # The property lives on the class; the value lives in the instance dict.
    assert isinstance(Temperature.__dict__["celsius"], property)
    assert t.__dict__ == {"_celsius": 100}
    print(f"{t.celsius}C = {t.fahrenheit}F")

    print("Executing: Descriptors\n")

    p = Product(price=10.0, quantity=3)
    assert p.total == 30.0
    assert p.__dict__ == {"_price": 10.0, "_quantity": 3}
    assert isinstance(Product.price, Positive)  # __get__ with instance=None returns the descriptor
    assert Product.quantity.name == "quantity"  # learned via __set_name__

    for field, bad in (("price", -1), ("quantity", 0)):
        try:
            setattr(p, field, bad)
            raise AssertionError("unreachable")
        except ValueError as error:
            assert field in str(error)
    print(f"Product total: {p.total}")

    # Methods are descriptors too: functions define __get__, which is how
    # `obj.method` becomes a bound method with `self` filled in.
    assert hasattr(Product.__init__, "__get__")
    assert p.__init__.__self__ is p  # type: ignore[attr-defined]

    print("Executing: __slots__\n")

    normal = PointWithDict(1, 2)
    normal.z = 3  # type: ignore[attr-defined]  # any new attribute is allowed
    assert normal.__dict__ == {"x": 1, "y": 2, "z": 3}

    slotted = PointWithSlots(1, 2)
    assert not hasattr(slotted, "__dict__")
    try:
        slotted.z = 3  # type: ignore[attr-defined]
        raise AssertionError("unreachable")
    except AttributeError:
        pass  # only the names in __slots__ exist

    # Each slot is itself a descriptor created on the class.
    assert type(PointWithSlots.__dict__["x"]).__name__ == "member_descriptor"
    slotted.x = 10
    assert (slotted.x, slotted.y) == (10, 2)
