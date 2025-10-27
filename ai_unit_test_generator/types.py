"""Data structures used throughout the AI Unit Test Generator.

The :class:`TestGenerationResult` dataclass encapsulates the output of the
test generation process. It contains both the generated test code and
optionally a separate reasoning section extracted from the LLM response.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class TestGenerationResult:
    """Container for the results of a test generation request.

    Attributes
    ----------
    code: str
        The raw test code returned by the LLM, ready to be written to a
        file on disk. Comments within the code may contain high‑level
        reasoning about why each test was generated.

    reasoning: Optional[str]
        A separate, human‑readable explanation of how the tests were
        constructed. Some prompts instruct the model to return a dedicated
        reasoning section; if that section is not present, this attribute
        will be ``None``.
    """

    code: str
    reasoning: Optional[str] = None