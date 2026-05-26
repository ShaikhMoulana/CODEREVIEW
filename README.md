# Polyglot Code Quality Analyzer

![CI Status](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)

An AI-powered static analysis tool for modern development. Unifies local offline scanners (Python) with LLM-powered scanners (Java, C#, C++, JS, TS) and automatically generates refactoring suggestions and test suites.

## Executive Overview
```text
┌─────────────────┐       ┌─────────────────┐       ┌──────────────────┐
│                 │       │ Offline Python  │       │                  │
│ Input Codebase  │ ─────▶│ Scanners (PEP8, │ ─────▶│ Aggregated Issue │
│ (Py, Java, C#)  │       │ Security, CC)   │       │ List             │
│                 │       └─────────────────┘       │                  │
│                 │       ┌─────────────────┐       │                  │
│                 │ ─────▶│ AI Polyglot     │ ─────▶│                  │
│                 │       │ Scanner         │       │                  │
└─────────────────┘       └─────────────────┘       └────────┬─────────┘
                                                             │
                                                    ┌────────▼─────────┐
                                                    │ AI Refactoring & │
                                                    │ Pytest/JUnit Gen │
                                                    └──────────────────┘

## Execution and Verification Guide

Follow these steps to manually verify the project and run the analyzer end-to-end.

Prerequisites
- Python 3.10+ (3.13 tested in this workspace)
- A working OpenAI API key set in the project `.env` file
- Install project dependencies (see `pyproject.toml` / `requirements.txt`)

1) Open the project root in your terminal

```powershell
cd "C:\Users\T460\Downloads\code review\code review"
```

2) Verify `.env` contains your OpenAI key

```powershell
type .env
# or open the file in your editor
```

Look for `OPENAI_API_KEY=sk-...` and confirm it is not the placeholder value.

3) Install dependencies (if not already installed)

Using pip (recommended in an isolated venv):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # PowerShell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4) Run the full test suite (verifies scanners, analyzers, generators, and RAG)

```powershell
python -m pytest tests/ -v
```

Expected: All tests pass (24 tests in this project).

5) Run the analyzer in offline (no-LLM) mode

```powershell
python -m src.main analyze tests/fixtures --no-llm --output offline_report.json
```

Verify `offline_report.json` appears and includes `file_reports` and `issues`.

6) Run the analyzer with LLM enabled (end-to-end)

```powershell
python -m src.main analyze tests/fixtures/sample_bad.py --output report.json
```

Expected outcomes:
- CLI shows `Generating AI refactoring...`
- `report.json` includes `refactored_code` and `generated_tests` fields for the file

7) Quick checks (useful one-liners)

Check LLM availability (Python):

```powershell
python -c "from src.config.models import get_llm_client; print(get_llm_client().is_available())"
```

Show a short summary of a generated report (PowerShell):

```powershell
python -c "import json; r=json.load(open('report.json')); print(r['summary'])"
```

8) Troubleshooting notes
- If `get_llm_client().is_available()` returns `False`, confirm `.env` is present and `OPENAI_API_KEY` is correct.
- If a scanner command (Bandit / Pylint) fails, ensure those packages are installed in the same Python environment used to run the analyzer.
- If ChromaDB errors appear, remove the local `chroma_db` directory to force a fresh index: `rm -r chroma_db` (or delete in Explorer).

9) CI integration example (GitHub Actions snippet)

```yaml
name: Code Quality Check
on: [push, pull_request]
jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Install Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: python -m pip install -r requirements.txt
      - name: Run Analyzer (Offline Mode)
        run: python -m src.main analyze src/ --no-llm --output report.json
      - name: Upload Report
        uses: actions/upload-artifact@v3
        with:
          name: analysis-report
          path: report.json
```

If you want, I can also add a short `verify_project.py` helper to the repo to run the checks automatically.
# Polyglot Code Quality Analyzer

![CI Status](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)

An AI-powered static analysis tool for modern development. Unifies local offline scanners (Python) with LLM-powered scanners (Java, C#, C++, JS, TS) and automatically generates refactoring suggestions and test suites.

## Executive Overview
```text
┌─────────────────┐       ┌─────────────────┐       ┌──────────────────┐
│                 │       │ Offline Python  │       │                  │
│ Input Codebase  │ ─────▶│ Scanners (PEP8, │ ─────▶│ Aggregated Issue │
│ (Py, Java, C#)  │       │ Security, CC)   │       │ List             │
│                 │       └─────────────────┘       │                  │
│                 │       ┌─────────────────┐       │                  │
│                 │ ─────▶│ AI Polyglot     │ ─────▶│                  │
│                 │       │ Scanner         │       │                  │
└─────────────────┘       └─────────────────┘       └────────┬─────────┘
                                                             │
                                                    ┌────────▼─────────┐
                                                    │ AI Refactoring & │
                                                    │ Pytest/JUnit Gen │
                                                    └──────────────────┘

## Execution and Verification Guide

Follow these steps to manually verify the project and run the analyzer end-to-end.

Prerequisites
- Python 3.10+ (3.13 tested in this workspace)
- A working OpenAI API key set in the project `.env` file
- Install project dependencies (see `pyproject.toml` / `requirements.txt`)

1) Open the project root in your terminal

```powershell
cd "C:\Users\T460\Downloads\code review\code review"
```

2) Verify `.env` contains your OpenAI key

```powershell
type .env
# or open the file in your editor
```

Look for `OPENAI_API_KEY=sk-...` and confirm it is not the placeholder value.

3) Install dependencies (if not already installed)

Using pip (recommended in an isolated venv):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # PowerShell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4) Run the full test suite (verifies scanners, analyzers, generators, and RAG)

```powershell
python -m pytest tests/ -v
```

Expected: All tests pass (24 tests in this project).

5) Run the analyzer in offline (no-LLM) mode

```powershell
python -m src.main analyze tests/fixtures --no-llm --output offline_report.json
```

Verify `offline_report.json` appears and includes `file_reports` and `issues`.

6) Run the analyzer with LLM enabled (end-to-end)

```powershell
python -m src.main analyze tests/fixtures/sample_bad.py --output report.json
```

Expected outcomes:
- CLI shows `Generating AI refactoring...`
- `report.json` includes `refactored_code` and `generated_tests` fields for the file

7) Quick checks (useful one-liners)

Check LLM availability (Python):

```powershell
python -c "from src.config.models import get_llm_client; print(get_llm_client().is_available())"
```

Show a short summary of a generated report (PowerShell):

```powershell
python -c "import json; r=json.load(open('report.json')); print(r['summary'])"
```

8) Troubleshooting notes
- If `get_llm_client().is_available()` returns `False`, confirm `.env` is present and `OPENAI_API_KEY` is correct.
- If a scanner command (Bandit / Pylint) fails, ensure those packages are installed in the same Python environment used to run the analyzer.
- If ChromaDB errors appear, remove the local `chroma_db` directory to force a fresh index: `rm -r chroma_db` (or delete in Explorer).

9) CI integration example (GitHub Actions snippet)

```yaml
name: Code Quality Check
on: [push, pull_request]
jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Install Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: python -m pip install -r requirements.txt
      - name: Run Analyzer (Offline Mode)
        run: python -m src.main analyze src/ --no-llm --output report.json
      - name: Upload Report
        uses: actions/upload-artifact@v3
        with:
          name: analysis-report
          path: report.json
```

If you want, I can also add a short `verify_project.py` helper to the repo to run the checks automatically.
# Polyglot Code Quality Analyzer

![CI Status](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)

An AI-powered static analysis tool for modern development. Unifies local offline scanners (Python) with LLM-powered scanners (Java, C#, C++, JS, TS) and automatically generates refactoring suggestions and test suites.

## Executive Overview
```text
┌─────────────────┐       ┌─────────────────┐       ┌──────────────────┐
│                 │       │ Offline Python  │       │                  │
│ Input Codebase  │ ─────▶│ Scanners (PEP8, │ ─────▶│ Aggregated Issue │
│ (Py, Java, C#)  │       │ Security, CC)   │       │ List             │
│                 │       └─────────────────┘       │                  │
│                 │       ┌─────────────────┐       │                  │
│                 │ ─────▶│ AI Polyglot     │ ─────▶│                  │
│                 │       │ Scanner         │       │                  │
└─────────────────┘       └─────────────────┘       └────────┬─────────┘
                                                             │
                                                    ┌────────▼─────────┐
                                                    │ AI Refactoring & │
                                                    │ Pytest/JUnit Gen │
                                                    └──────────────────┘

                                                    ## Execution and Verification Guide

                                                    Follow these steps to manually verify the project and run the analyzer end-to-end.

                                                    Prerequisites
                                                    - Python 3.10+ (3.13 tested in this workspace)
                                                    - A working OpenAI API key set in the project `.env` file
                                                    - Install project dependencies (see `pyproject.toml` / `requirements.txt`)

                                                    1) Open the project root in your terminal

                                                    ```powershell
                                                    cd "C:\Users\T460\Downloads\code review\code review"
                                                    ```

                                                    2) Verify `.env` contains your OpenAI key

                                                    ```powershell
                                                    type .env
                                                    # or open the file in your editor
                                                    ```

                                                    Look for `OPENAI_API_KEY=sk-...` and confirm it is not the placeholder value.

                                                    3) Install dependencies (if not already installed)

                                                    Using pip (recommended in an isolated venv):

                                                    ```powershell
                                                    python -m venv .venv
                                                    .\.venv\Scripts\Activate.ps1    # PowerShell
                                                    python -m pip install --upgrade pip
                                                    python -m pip install -r requirements.txt
                                                    ```

                                                    4) Run the full test suite (verifies scanners, analyzers, generators, and RAG)

                                                    ```powershell
                                                    python -m pytest tests/ -v
                                                    ```

                                                    Expected: All tests pass (24 tests in this project).

                                                    5) Run the analyzer in offline (no-LLM) mode

                                                    ```powershell
                                                    python -m src.main analyze tests/fixtures --no-llm --output offline_report.json
                                                    ```

                                                    Verify `offline_report.json` appears and includes `file_reports` and `issues`.

                                                    6) Run the analyzer with LLM enabled (end-to-end)

                                                    ```powershell
                                                    python -m src.main analyze tests/fixtures/sample_bad.py --output report.json
                                                    ```

                                                    Expected outcomes:
                                                    - CLI shows `Generating AI refactoring...`
                                                    - `report.json` includes `refactored_code` and `generated_tests` fields for the file

                                                    7) Quick checks (useful one-liners)

                                                    Check LLM availability (Python):

                                                    ```powershell
                                                    python -c "from src.config.models import get_llm_client; print(get_llm_client().is_available())"
                                                    ```

                                                    Show a short summary of a generated report (PowerShell):

                                                    ```powershell
                                                    python -c "import json; r=json.load(open('report.json')); print(r['summary'])"
                                                    ```

                                                    8) Troubleshooting notes
                                                    - If `get_llm_client().is_available()` returns `False`, confirm `.env` is present and `OPENAI_API_KEY` is correct.
                                                    - If a scanner command (Bandit / Pylint) fails, ensure those packages are installed in the same Python environment used to run the analyzer.
                                                    - If ChromaDB errors appear, remove the local `chroma_db` directory to force a fresh index: `rm -r chroma_db` (or delete in Explorer).

                                                    9) CI integration example (GitHub Actions snippet)

                                                    ```yaml
                                                    name: Code Quality Check
                                                    on: [push, pull_request]
                                                    jobs:
                                                        analyze:
                                                            runs-on: ubuntu-latest
                                                            steps:
                                                                - uses: actions/checkout@v3
                                                                - name: Install Python
                                                                    uses: actions/setup-python@v4
                                                                    with:
                                                                        python-version: '3.11'
                                                                - name: Install dependencies
                                                                    run: python -m pip install -r requirements.txt
                                                                - name: Run Analyzer (Offline Mode)
                                                                    run: python -m src.main analyze src/ --no-llm --output report.json
                                                                - name: Upload Report
                                                                    uses: actions/upload-artifact@v3
                                                                    with:
                                                                        name: analysis-report
                                                                        path: report.json
                                                    ```

                                                    If you want, I can also add a short `verify_project.py` helper to the repo to run the checks automatically.

```

## Project Structure (Detailed)
```
polyglot-code-quality-analyzer/
│
├── README.md
├── pyproject.toml
├── requirements.txt
├── .env
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── main.py                          # CLI entry point (Typer)
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py                  # Env vars, model config
│   │   └── models.py                    # LLM abstraction layer
│   │
│   ├── scanners/                        # Static analysis tools
│   │   ├── __init__.py
│   │   ├── base_scanner.py              # Abstract base class
│   │   ├── complexity_scanner.py        # Radon (cyclomatic, cognitive)
│   │   ├── ast_scanner.py               # AST analysis (code structure)
│   │   ├── security_scanner.py          # Bandit (security issues)
│   │   ├── style_scanner.py             # Pylint (style violations)
│   │   ├── duplication_scanner.py       # Code duplication detection
│   │   └── llm_polyglot_scanner.py      # OpenAI (Java, C#, C++, JS, TS)
│   │
│   ├── rag_engine/                      # RAG for pattern retrieval
│   │   ├── __init__.py
│   │   ├── indexer.py                   # Index code files → vector store
│   │   ├── retriever.py                 # Retrieve similar patterns
│   │   └── vector_store.py              # Chroma setup
│   │
│   ├── analyzers/                       # Post-processing & LLM reasoning
│   │   ├── __init__.py
│   │   ├── quality_analyzer.py          # Aggregate scanner results
│   │   ├── llm_reasoner.py              # LLM-based deeper analysis
│   │   ├── categorizer.py               # Group issues by category
│   │   ├── priority.py                  # Assign priority (High/Med/Low)
│   │   └── deduplicator.py              # Remove duplicate issues
│   │
│   ├── generators/                      # Code generation (refactoring + tests)
│   │   ├── __init__.py
│   │   ├── refactoring_generator.py     # LLM → refactored code
│   │   ├── test_generator.py            # LLM → unit tests
│   │   └── snippet_formatter.py         # Format code output
│   │
│   ├── report/                          # Report generation
│   │   ├── __init__.py
│   │   ├── schema.py                    # Pydantic models (Issue, Report)
│   │   ├── json_reporter.py             # JSON output
│   │   ├── markdown_reporter.py         # Markdown output
│   │   └── utils.py                     # Formatting helpers
│   │
│   └── utils/
│       ├── __init__.py
│       ├── file_utils.py                # File I/O
│       ├── logger.py                    # Logging setup
│       └── exec.py                      # Subprocess execution
│
├── tests/
│   ├── __init__.py
│   ├── test_scanners.py                 # Unit tests for scanners
│   ├── test_analyzers.py                # Unit tests for analyzers
│   ├── test_generators.py               # Unit tests for generators
│   ├── test_rag_engine.py               # Unit tests for RAG
│   └── fixtures/                        # Sample code for testing
│
├── examples/
│   ├── sample_code.py                   # Example input code
│   ├── sample_report.json               # Example output
│   └── sample_report.md                 # Example markdown report
│
├── docs/
│   ├── ARCHITECTURE.md                  # Design overview
│   ├── SETUP.md                         # Installation guide
│   └── USAGE.md                         # How to use
│
└── .github/
    └── workflows/
        └── ci.yml                       # GitHub Actions (linting, tests)
```
