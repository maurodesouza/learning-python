"""Class 15: Modules and Packages.

Every `.py` file is a module; a folder with `__init__.py` is a package. The
example package used here lives in `src/modules/`.
"""

import importlib
import math
import sys
from collections import Counter as Tally
from os import path as os_path
from pathlib import Path

import modules
import modules.fruit.apple
import modules.script
from modules import PACKAGE_NAME
from modules.fruit import Orange
from modules.helpers import describe


def run() -> None:
    print("Executing: import forms\n")

    # `import x`: binds the module object; access its names with `x.name`.
    assert math.sqrt(16) == 4.0

    # `from x import y`: binds only `y` in this module.
    assert describe("kiwi", "green") == "The kiwi is green"

    # `as` renames what was imported (handy for long or clashing names).
    assert Tally("aab")["a"] == 2
    assert os_path.join("a", "b") == "a" + os_path.sep + "b"

    # `from x import *` imports what `__all__` lists. It's discouraged in real code
    # because you can't tell where a name came from, so it's only shown here:
    # from modules import *  # brings Apple, Orange and PACKAGE_NAME
    assert modules.__all__ == ["Apple", "Orange", "PACKAGE_NAME"]

    print("Executing: modules are objects\n")

    # A module is a regular object with attributes.
    assert type(math).__name__ == "module"
    assert modules.fruit.apple.__name__ == "modules.fruit.apple"
    assert Path(modules.fruit.apple.__file__).parts[-3:] == ("modules", "fruit", "apple.py")

    # Modules are imported only ONCE per process and cached in `sys.modules`.
    assert sys.modules["modules"] is modules
    assert importlib.import_module("modules") is modules

    # `importlib.import_module` imports by string, e.g. names starting with a digit
    # (this is how `src/main.py` loads `classes.basic.15_modules_and_packages`).
    this_lesson = importlib.import_module("classes.basic.15_modules_and_packages")
    assert this_lesson.run is run

    print("Executing: packages and __init__.py\n")

    # `modules/__init__.py` re-exports names from its subpackage, so both paths work.
    assert modules.Apple is modules.fruit.Apple is modules.fruit.apple.Apple
    assert PACKAGE_NAME == "modules"
    assert modules.Apple().describe() == "The apple is red"
    assert Orange().describe() == "The orange is orange"

    # A package has `__path__` (where to look for its submodules); a plain module doesn't.
    assert hasattr(modules, "__path__")
    assert not hasattr(modules.helpers, "__path__")

    print("Executing: relative imports\n")

    # Inside a package, `from .x import y` means "x next to me" and `..x` "x one level up".
    # `modules/fruit/apple.py` does `from ..helpers import describe`:
    assert modules.fruit.apple.describe is describe

    # `__package__` is what relative imports resolve against.
    assert modules.fruit.apple.__package__ == "modules.fruit"

    # Relative imports only work inside a package. In a top-level script:
    # from .helpers import describe  # ImportError: attempted relative import with no known parent package

    print("Executing: __name__ == '__main__'\n")

    # When imported (see the top of this file), `__name__` is the dotted module name...
    assert modules.script.EXECUTED_AS == "modules.script"

    # ...and the `if __name__ == "__main__":` block did NOT run. When the file is executed
    # directly (`cd src && python3 -m modules.script`), `__name__` is "__main__" and it runs.
    # This lesson's runner is itself guarded that way: `src/main.py` calls `main()` only
    # when executed, not when the tests import it.
    assert modules.script.main() == "The banana is yellow"

    print("Executing: private names\n")

    # A leading underscore is a convention for "internal", not real privacy.
    assert modules.helpers._private_helper() == "internal"
