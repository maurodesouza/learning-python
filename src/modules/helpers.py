"""Shared helpers of the `modules` package."""


def describe(name: str, color: str) -> str:
    return f"The {name} is {color}"


def _private_helper() -> str:
    # A leading underscore means "internal": not exported by `import *`.
    return "internal"
