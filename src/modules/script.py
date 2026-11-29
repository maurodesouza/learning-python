"""A module that can also be executed as a script.

`__name__` is the module's dotted name (`"modules.script"`) when it is imported,
and `"__main__"` when it is executed directly:

    cd src && python3 -m modules.script
"""

from .helpers import describe

EXECUTED_AS = __name__


def main() -> str:
    return describe("banana", "yellow")


if __name__ == "__main__":
    # Only runs with `python3 -m modules.script`, never on `import`.
    print(main())
