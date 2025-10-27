"""Top‑level package for the AI Unit Test Generator.

This package contains the core logic for generating unit tests for Python
and JavaScript/TypeScript projects using large language models (LLMs). The
main entrypoints are exposed via the :mod:`generator` module as well as
the command line interface defined in :mod:`cli`.

The goal of this project is to streamline the process of writing unit tests
by automatically producing test cases with explanations. These generated
tests leverage the popular ``pytest`` framework for Python code and
``Jest`` for JavaScript/TypeScript code. Tests are accompanied by
human‑readable reasoning in the form of comments explaining why each
assertion is made.

Example:

.. code-block:: python

   from ai_unit_test_generator.generator import generate_tests_for_file

   tests = generate_tests_for_file("path/to/my_module.py")
   print(tests.code)
   print(tests.reasoning)

To use this package as a CLI tool, run::

   python -m ai_unit_test_generator.cli --help

"""

from .generator import generate_tests_for_file, generate_tests
from .types import TestGenerationResult

__all__ = [
    "generate_tests_for_file",
    "generate_tests",
    "TestGenerationResult",
]