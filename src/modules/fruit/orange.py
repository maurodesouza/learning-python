"""Another module of the `modules.fruit` package."""

from ..helpers import describe


class Orange:
    color = "orange"

    def describe(self) -> str:
        return describe("orange", self.color)
