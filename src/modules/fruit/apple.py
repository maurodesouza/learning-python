"""An example module inside the `modules.fruit` package."""

# `..` goes one package up: modules/helpers.py
from ..helpers import describe


class Apple:
    color = "red"

    def describe(self) -> str:
        return describe("apple", self.color)
