<!--
  AI Unit Test Generator

  This repository contains a simple yet powerful tool for automatically
  generating unit tests for your existing Python and JavaScript/TypeScript
  codebases. Leveraging state‑of‑the‑art large language models (LLMs), it
  produces valid `pytest` and `jest` test suites along with human‑readable
  explanations of why each test exists. The goal is to reduce the
  friction involved in writing good tests and to provide a starting point
  for comprehensive test coverage.
-->

# AI Unit Test Generator


Generate unit tests from your code using artificial intelligence. This tool reads
your source files and automatically produces test cases in the appropriate
framework—**pytest** for Python and **Jest** for JavaScript/TypeScript—along
with a concise explanation of the testing strategy. By automating the boilerplate
of writing tests, you can focus on building features and refining test cases.


## ✨ Key Features

- **Language Detection** – Infers the language of your source file (`.py`, `.js`,
  `.ts`, etc.) and selects the corresponding testing framework automatically.
- **OpenAI‑Powered** – Harnesses the power of OpenAI models (defaults to
  `gpt‑4‑turbo`) to understand your code and generate meaningful test cases.
- **Reasoning Included** – Optionally prints a human‑readable explanation
  detailing why each test was chosen, helping you understand the test logic and
  modify it as needed.
- **Customisable Output** – Specify the output file path or let the tool write to
  standard output. It will create directories on demand.
- **Flexible Configuration** – Configure the model, temperature, and maximum
  tokens via command line options. API keys can be supplied via an argument
  or an environment variable.

## 🚀 Getting Started

### Prerequisites

This project requires **Python 3.8+**. You will also need access to the
OpenAI API. Sign up for an API key at [openai.com](https://openai.com/api/).

### Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/your‑username/ai-unit-test-generator.git
   cd ai-unit-test-generator
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   .\.venv\Scripts\activate   # Windows
   ```

3. Install the required dependencies:

   ```bash
   pip install openai
   ```

### Configuration

Set your OpenAI API key in the `OPENAI_API_KEY` environment variable:

```bash
export OPENAI_API_KEY=sk-...
```

Alternatively, you can pass the API key via the `--api-key` command line option.

## 🧪 Usage

Generate tests from a Python or JavaScript file:

```bash
python -m ai_unit_test_generator.cli path/to/your_module.py -o tests/
```

The example above reads `your_module.py`, generates `pytest` tests, and
writes them to `tests/test_your_module.test.py` in the `tests` directory.

You can also print the tests directly to the console:

```bash
python -m ai_unit_test_generator.cli path/to/your_module.js --print-reasoning
```

#### Command‑Line Options

| Option               | Description                                                          |
|----------------------|----------------------------------------------------------------------|
| `source_file`        | Path to the source code file (Python or JavaScript/TypeScript).      |
| `-o`, `--output`     | File or directory to write the generated tests. If a directory is     |
|                      | provided, the file name will be derived from the source file.         |
| `--model`            | OpenAI model identifier to use (default: `gpt‑4‑turbo`).             |
| `--temperature`      | Sampling temperature (0.0 for deterministic results).               |
| `--max-tokens`       | Maximum number of tokens in the response.                            |
| `--api-key`          | Explicit OpenAI API key (overrides `OPENAI_API_KEY` env variable).    |
| `--print-reasoning`  | Print the reasoning behind the tests after generation.               |

## 📦 Examples

This repository includes an `examples/` folder with simple Python and
JavaScript modules. You can test the generator on these files:

```bash
python -m ai_unit_test_generator.cli examples/sample_code.py --print-reasoning
```

## ⚠️ Limitations

- **Quality of Tests** – While large language models are adept at understanding
  code, the generated tests may not cover every edge case or reflect your
  project's specific testing philosophy. Review and refine the generated tests
  before committing them.
- **API Costs** – Using OpenAI’s API incurs cost based on the number of tokens
  processed. Keep an eye on your usage to avoid unexpected charges.
- **Privacy Considerations** – Your source code is sent to the OpenAI API.
  Avoid using this tool on proprietary or sensitive code without reviewing
  OpenAI’s data usage policies.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file
for details.

## 💡 Contributing

Contributions are welcome! If you encounter an issue or have an idea for an
improvement, please open an issue or submit a pull request. When contributing,
follow the existing code style and include unit tests for new functionality.

## 🙏 Acknowledgements

This tool was inspired by the growing ecosystem of AI‑powered developer tools
and by open‑source projects that integrate LLMs into testing workflows. It
builds upon the amazing work of the open source community and the capabilities
provided by OpenAI.
