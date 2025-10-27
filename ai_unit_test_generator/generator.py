"""Core logic for generating unit tests using a language model.

This module provides functions to detect the programming language of a given
source file, construct prompts for a large language model, call the
OpenAI API to generate unit tests, and parse the results. It does not
automatically write files to disk; that responsibility lies with the CLI
layer. See :mod:`ai_unit_test_generator.cli` for details on command–line
usage.

Note
----
The OpenAI client library must be installed at runtime for this module to
function correctly. You can add ``openai`` to your project's requirements.
Make sure to configure your API key via the ``OPENAI_API_KEY`` environment
variable or by passing it explicitly to the generation functions.
"""

from __future__ import annotations

import json
import os
import pathlib
from typing import List, Optional, Tuple

from .types import TestGenerationResult


def detect_language(file_path: str) -> Optional[str]:
    """Infer the programming language of a file based on its extension.

    Parameters
    ----------
    file_path: str
        The path to the source file.

    Returns
    -------
    Optional[str]
        ``'python'`` for Python files, ``'javascript'`` for JavaScript or
        TypeScript files, or ``None`` if the extension cannot be mapped to
        a supported language.
    """
    ext = pathlib.Path(file_path).suffix.lower()
    if ext in {".py", ".pyw"}:
        return "python"
    if ext in {".js", ".jsx", ".ts", ".tsx"}:
        return "javascript"
    return None


def _build_messages(source_code: str, language: str) -> List[dict]:
    """Construct the message list for the chat completion request.

    The returned list is designed for the OpenAI ChatCompletion API. It
    instructs the model to produce unit tests using the appropriate test
    framework and to return both the generated tests and reasoning in a
    machine‑readable format.

    Parameters
    ----------
    source_code: str
        The contents of the source file.

    language: str
        The inferred language (``'python'`` or ``'javascript'``).

    Returns
    -------
    List[dict]
        A list of message objects with ``role`` and ``content`` keys.
    """
    system_prompt = (
        "You are an expert software testing assistant. Given a piece of "
        "source code, your task is to generate comprehensive unit tests "
        "and provide a concise explanation of your test design. Use the "
        "PyTest framework for Python code or the Jest framework for "
        "JavaScript/TypeScript code."
    )
    # Additional instructions to ensure structured output
    instructions = (
        "Respond in JSON format with two top‑level keys: \n"
        "- 'tests': A string containing only the test code (no backticks).\n"
        "- 'reasoning': A string explaining the logic behind your test cases.\n"
        "Make sure the test code is valid {lang} and uses the appropriate unit "
        "testing framework. Do not include the original source code in your response."
    ).format(lang="Python" if language == "python" else "JavaScript")
    user_prompt = (
        f"Here is a snippet of {language} code for which I need unit tests:\n"
        "\n"
        f"""{source_code}"""\n\n"
        "Please generate the tests and explain your reasoning."
    )
    return [
        {"role": "system", "content": system_prompt},
        {"role": "system", "content": instructions},
        {"role": "user", "content": user_prompt},
    ]


def _parse_response(response_content: str) -> TestGenerationResult:
    """Attempt to parse the model response as JSON.

    The model is instructed to return a JSON object with ``tests`` and
    ``reasoning`` keys. If parsing fails, the entire response is treated
    as test code with no separate reasoning section.

    Parameters
    ----------
    response_content: str
        The raw string returned by the model.

    Returns
    -------
    TestGenerationResult
        An object containing the generated test code and optional reasoning.
    """
    try:
        data = json.loads(response_content)
    except json.JSONDecodeError:
        # Return the full response as code; no separate reasoning
        return TestGenerationResult(code=response_content.strip(), reasoning=None)
    tests = data.get("tests")
    reasoning = data.get("reasoning")
    return TestGenerationResult(code=str(tests or "").strip(), reasoning=str(reasoning or "").strip() or None)


def generate_tests(
    source_code: str,
    language: str,
    *,
    model: str = "gpt-4-turbo",
    temperature: float = 0.0,
    max_tokens: int = 2000,
    openai_api_key: Optional[str] = None,
) -> TestGenerationResult:
    """Call the OpenAI API to generate unit tests for the given source code.

    Parameters
    ----------
    source_code: str
        The contents of the source file.

    language: str
        The language of the source code (``'python'`` or ``'javascript'``).

    model: str, optional
        The identifier of the OpenAI model to use. Defaults to ``'gpt-4-turbo'``.

    temperature: float, optional
        The sampling temperature for the generation. Lower values make the
        output more deterministic. Defaults to ``0.0``.

    max_tokens: int, optional
        The maximum number of tokens to generate in the response. Defaults
        to ``2000``.

    openai_api_key: Optional[str], optional
        An explicit API key for the OpenAI client. If not provided, the
        ``OPENAI_API_KEY`` environment variable will be used.

    Returns
    -------
    TestGenerationResult
        The generated test code and accompanying reasoning.
    """
    import importlib

    # Dynamically import openai to avoid raising ImportError at import time
    try:
        openai = importlib.import_module("openai")
    except ImportError as exc:
        raise RuntimeError(
            "The 'openai' package is required to generate unit tests. "
            "Install it with 'pip install openai'."
        ) from exc

    # Set the API key from either the explicit argument or environment
    api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "No OpenAI API key provided. Set the OPENAI_API_KEY environment "
            "variable or pass `openai_api_key` to generate_tests()."
        )
    openai.api_key = api_key

    messages = _build_messages(source_code, language)
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        n=1,
    )
    content = response.choices[0].message.content
    return _parse_response(content)


def generate_tests_for_file(
    file_path: str,
    *,
    model: str = "gpt-4-turbo",
    temperature: float = 0.0,
    max_tokens: int = 2000,
    openai_api_key: Optional[str] = None,
) -> TestGenerationResult:
    """Load a source file from disk and generate unit tests for it.

    This convenience function performs language detection based on the file
    extension, reads the file, and delegates to :func:`generate_tests` to
    produce the tests and reasoning.

    Parameters
    ----------
    file_path: str
        Path to the source file from which to generate unit tests.

    model, temperature, max_tokens, openai_api_key: optional
        Passed directly to :func:`generate_tests`.

    Returns
    -------
    TestGenerationResult
        The generated test code and accompanying reasoning.
    """
    language = detect_language(file_path)
    if language is None:
        raise ValueError(
            f"Could not infer language from file extension for '{file_path}'. "
            "Supported extensions: .py, .pyw, .js, .jsx, .ts, .tsx."
        )
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()
    return generate_tests(
        source,
        language,
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        openai_api_key=openai_api_key,
    )