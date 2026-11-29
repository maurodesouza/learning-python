"""Class 14: Exceptions.

Errors in Python are objects that are raised and caught: `try` / `except` /
`else` / `finally`, `raise`, custom exceptions, chaining and exception groups.
"""


class BankError(Exception):
    """Base class for the errors of our little bank, so callers can catch all of them."""


class InsufficientFunds(BankError):
    def __init__(self, balance: float, amount: float) -> None:
        super().__init__(f"cannot withdraw {amount}, balance is {balance}")
        self.balance = balance
        self.amount = amount


class ConfigError(Exception):
    pass


def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("amount must be positive")

    if amount > balance:
        raise InsufficientFunds(balance, amount)

    return balance - amount


def load_port(raw: str) -> int:
    try:
        return int(raw)
    except ValueError as error:
        # `raise ... from error` keeps the original error as `__cause__`.
        raise ConfigError(f"invalid port {raw!r}") from error


def run() -> None:
    print("Executing: try / except\n")

    # Without try, this would stop the program:
    # int("abc")  # ValueError: invalid literal for int() with base 10: 'abc'

    try:
        int("abc")
        caught = None
    except ValueError as error:
        caught = error

    assert isinstance(caught, ValueError)
    assert "invalid literal" in str(caught)

    # Several types in one except (a tuple), or several except clauses (first match wins).
    def safe_divide(a: object, b: object) -> str:
        try:
            return str(a / b)  # type: ignore[operator]
        except ZeroDivisionError:
            return "division by zero"
        except (TypeError, ValueError):
            return "bad types"

    assert safe_divide(10, 2) == "5.0"
    assert safe_divide(1, 0) == "division by zero"
    assert safe_divide("a", 2) == "bad types"

    print("Executing: else and finally\n")

    log = []

    def attempt(value: str) -> None:
        try:
            number = int(value)
        except ValueError:
            log.append("error")
        else:
            # Runs only when the try block raised nothing.
            log.append(f"ok {number}")
        finally:
            # Always runs: success, error, or even `return` inside the try.
            log.append("cleanup")

    attempt("7")
    attempt("x")
    assert log == ["ok 7", "cleanup", "error", "cleanup"]

    print("Executing: raising and custom exceptions\n")

    assert withdraw(100, 30) == 70

    try:
        withdraw(50, 80)
    except InsufficientFunds as error:
        assert error.balance == 50 and error.amount == 80
        assert str(error) == "cannot withdraw 80, balance is 50"

    # Catching the base class catches every subclass.
    try:
        withdraw(10, 20)
    except BankError as error:
        assert type(error) is InsufficientFunds

    assert issubclass(InsufficientFunds, Exception)

    print("Executing: re-raising and chaining\n")

    # A bare `raise` inside except re-raises the same exception.
    try:
        try:
            withdraw(1, -5)
        except ValueError:
            raise
    except ValueError as error:
        assert str(error) == "amount must be positive"

    # `raise X from Y` sets __cause__ (an explicit "this happened because of that").
    try:
        load_port("eighty")
    except ConfigError as error:
        assert isinstance(error.__cause__, ValueError)

    # Raising inside except WITHOUT `from` sets __context__ (implicit chaining).
    try:
        try:
            {}["missing"]
        except KeyError:
            raise RuntimeError("lookup failed")
    except RuntimeError as error:
        assert isinstance(error.__context__, KeyError)

    # `from None` hides the original error from the traceback.
    try:
        try:
            {}["missing"]
        except KeyError:
            raise RuntimeError("clean") from None
    except RuntimeError as error:
        assert error.__cause__ is None and error.__suppress_context__ is True

    print("Executing: exception groups and except*\n")

    # An ExceptionGroup carries several unrelated errors at once (e.g. from concurrent tasks).
    def validate(user: dict) -> None:
        errors: list[Exception] = []

        if not user.get("name"):
            errors.append(ValueError("name is required"))

        if not isinstance(user.get("age"), int):
            errors.append(TypeError("age must be an int"))

        if errors:
            raise ExceptionGroup("invalid user", errors)

    value_errors: list[str] = []
    type_errors: list[str] = []

    # `except*` handles each matching part of the group; several clauses can run.
    try:
        validate({"name": "", "age": "ten"})
    except* ValueError as group:
        value_errors = [str(error) for error in group.exceptions]
    except* TypeError as group:
        type_errors = [str(error) for error in group.exceptions]

    assert value_errors == ["name is required"]
    assert type_errors == ["age must be an int"]

    # Parts not handled by any except* are re-raised as a (smaller) group.
    try:
        try:
            raise ExceptionGroup("mixed", [KeyError("k"), OSError("disk")])
        except* KeyError:
            pass
    except ExceptionGroup as remaining:
        assert len(remaining.exceptions) == 1
        assert isinstance(remaining.exceptions[0], OSError)

    print("Executing: add_note\n")

    # Notes add extra context that shows up in the traceback.
    try:
        try:
            int("x")
        except ValueError as error:
            error.add_note("while parsing the config file")
            raise
    except ValueError as error:
        assert error.__notes__ == ["while parsing the config file"]
