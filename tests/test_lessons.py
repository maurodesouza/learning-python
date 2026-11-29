"""Runs every registered lesson.

Each lesson proves its claims with `assert`, so a lesson that runs to the end
without raising means everything it says is true.
"""

import contextlib
import importlib
import io
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import main  # noqa: E402


class TestLessons(unittest.TestCase):
    def test_every_lesson_runs(self) -> None:
        for number, module_path in sorted(main.CLASSES.items()):
            with self.subTest(class_number=number, module=module_path):
                module = importlib.import_module(module_path)

                with contextlib.redirect_stdout(io.StringIO()):
                    module.run()


if __name__ == "__main__":
    unittest.main()
