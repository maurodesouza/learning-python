"""The `fruit` subpackage: re-exports the classes of its modules."""

# `.apple` = the module apple.py next to this file.
from .apple import Apple
from .orange import Orange

__all__ = ["Apple", "Orange"]
