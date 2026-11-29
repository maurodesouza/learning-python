"""Entry point: runs one lesson ("class") at a time.

Change `CURRENT_CLASS` to the number of the lesson you want to run, then:

    python3 src/main.py

Lesson files start with a number (`1_variables_and_mutability.py`), which is
not a valid name for an `import` statement, so the registry keeps the dotted
module path as a string and `importlib.import_module` loads it.
"""

import importlib

from exercises import index as exercises

CURRENT_CLASS: int = 40

CLASSES: dict[int, str] = {
    1: "classes.basic.1_variables_and_mutability",
    2: "classes.basic.2_scopes",
    3: "classes.basic.3_scalar_types",
    4: "classes.basic.4_strings",
    5: "classes.basic.5_lists",
    6: "classes.basic.6_tuples",
    7: "classes.basic.7_dicts",
    8: "classes.basic.8_sets",
    9: "classes.basic.9_object_model",
    10: "classes.basic.10_functions",
    11: "classes.basic.11_flow_control",
    12: "classes.basic.12_comprehensions",
    13: "classes.basic.13_match",
    14: "classes.basic.14_exceptions",
    15: "classes.basic.15_modules_and_packages",
    16: "classes.basic.16_classes",
    17: "classes.basic.17_inheritance",
    18: "classes.basic.18_dataclasses",
    19: "classes.basic.19_enums",
    20: "classes.basic.20_type_hints",

    21: "classes.functional.lambdas",
    22: "classes.functional.closures",
    23: "classes.functional.decorators",
    24: "classes.functional.functools_lesson",

    25: "classes.iterators.iterator_protocol",
    26: "classes.iterators.generators",
    27: "classes.iterators.yield_from",
    28: "classes.iterators.itertools_lesson",

    29: "classes.data_model.dunder_methods",
    30: "classes.data_model.properties_and_descriptors",
    31: "classes.data_model.protocols",
    32: "classes.data_model.context_managers",

    33: "classes.concurrency.threads",
    34: "classes.concurrency.locks",
    35: "classes.concurrency.queues",
    36: "classes.concurrency.sync_primitives",
    37: "classes.concurrency.thread_pool",
    38: "classes.concurrency.multiprocessing_lesson",
    39: "classes.concurrency.asyncio_basics",
    40: "classes.concurrency.asyncio_sync",
}


def main() -> None:
    module_path = CLASSES.get(CURRENT_CLASS)

    if module_path is None:
        exercises.run()
        return

    importlib.import_module(module_path).run()


if __name__ == "__main__":
    main()
