"""Command line interface for the AI Unit Test Generator.

This module exposes a CLI entrypoint for generating unit tests from source
files. It wraps the core functionality defined in
``ai_unit_test_generator.generator`` and handles file I/O, option
parsing, and user messaging.

Example usage::

    python -m ai_unit_test_generator.cli mymodule.py -o tests/test_mymodule.py

Use ``python -m ai_unit_test_generator.cli --help`` to see all available
options.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .generator import detect_language, generate_tests_for_file


def _construct_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Automatically generate unit tests for a given source file using "
            "OpenAI's language models. Supports Python (PyTest) and "
            "JavaScript/TypeScript (Jest)."
        ),
        epilog=(
            "Note: An OpenAI API key is required. Set it via the "
            "OPENAI_API_KEY environment variable or pass it using the "
            "--api-key option."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "source_file",
        type=str,
        help="Path to the source code file for which to generate tests",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=None,
        help=(
            "Path to write the generated test file. When omitted, the tests "
            "will be printed to standard output. If a path ending with a "
            "directory separator is provided, the file name will be derived "
            "from the source file name."
        ),
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4-turbo",
        help="OpenAI model identifier to use for generation",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        help="Sampling temperature for the generation (0.0 for deterministic output)",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=2000,
        help="Maximum number of tokens to generate in the response",
    )
    parser.add_argument(
        "--api-key",
        type=str,
        default=None,
        help="Explicit OpenAI API key (overrides OPENAI_API_KEY environment variable)",
    )
    parser.add_argument(
        "--print-reasoning",
        action="store_true",
        help="Print the reasoning behind the generated tests after the test code",
    )
    return parser


def _resolve_output_path(output: str | None, source_file: str, language: str) -> Path | None:
    """Resolve the output file path based on user input.

    If the user supplies a directory path (ending with a slash) the file name is
    derived from the source file name. Otherwise the output is treated as a
    file path. Returns None if output is None.
    """
    if output is None:
        return None
    output_path = Path(output)
    if output.endswith(("/", "\\")):
        base_name = Path(source_file).stem
        suffix = ".test.py" if language == "python" else ".test.js"
        return output_path / f"test_{base_name}{suffix}"
    return output_path


def main(argv: list[str] | None = None) -> int:
    parser = _construct_arg_parser()
    args = parser.parse_args(argv)

    source_path = Path(args.source_file)
    if not source_path.is_file():
        parser.error(f"Source file '{source_path}' does not exist or is not a file.")

    # Detect language from extension
    language = detect_language(str(source_path))
    if language is None:
        parser.error(
            "Could not infer language from source file extension. Supported "
            "extensions: .py, .pyw, .js, .jsx, .ts, .tsx."
        )

    output_path = _resolve_output_path(args.output, str(source_path), language)

    try:
        result = generate_tests_for_file(
            str(source_path),
            model=args.model,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            openai_api_key=args.api_key,
        )
    except Exception as exc:
        parser.error(str(exc))

    # Write tests to file or print to stdout
    if output_path is None:
        sys.stdout.write(result.code)
        sys.stdout.write("\n")
    else:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as out_file:
            out_file.write(result.code)
        print(f"Generated tests written to {output_path}")

    if args.print_reasoning and result.reasoning:
        print("\nReasoning:\n")
        print(result.reasoning)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())