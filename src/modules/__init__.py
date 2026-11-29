"""Example package used by class 15 (modules and packages).

A folder with an `__init__.py` is a *regular package*. This file runs the first
time the package is imported, and whatever it defines becomes `modules.<name>`.
"""

# Relative import: "from the `fruit` subpackage of THIS package".
from .fruit import Apple, Orange

# `__all__` lists what `from modules import *` exports.
__all__ = ["Apple", "Orange", "PACKAGE_NAME"]

PACKAGE_NAME = "modules"
