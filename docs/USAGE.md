# Usage Guide

## Analyze a Single File

```bash
uv run python src/main.py analyze path/to/yourfile.py
```

## Analyze a Directory

```bash
uv run python src/main.py analyze src/
```

## Advanced Options

```bash
# Save Report to JSON
uv run python src/main.py analyze src/ --output report.json

# Save Report to Markdown
uv run python src/main.py analyze src/ --output report.md

# Skip LLM (Offline/Fast Mode)
uv run python src/main.py analyze src/ --no-llm

# Switch LLM Model
uv run python src/main.py analyze src/ --model gpt-4o

# Enable verbose logging
uv run python src/main.py analyze src/ --verbose
```

## Vector Store Management (ChromaDB)

The vector database is automatically created and populated during analysis. To reset or clear the vector store, you can delete the local storage directory (e.g., `.chroma` in the project root or the path specified in your `.env`). You can also explicitly reindex files:

```bash
uv run python src/main.py index src/
```

## Sample Output

When running the analysis in the terminal, you can expect an output similar to this:

```
[INFO] Discovered 12 files in src/
[INFO] Running AST Scanner... Found 3 issues
[INFO] Running Security Scanner... Found 1 issue
[INFO] Deduplicating issues...
[INFO] Requesting LLM Refactoring for top 10 issues...

╔═════════════════════════════════════════════════════════════════════╗
║                   Python Code Quality Analysis                      ║
╠═════════════════════════════════════════════════════════════════════╣
║ Target: src/                                                        ║
║ Total Files Analyzed: 12                                            ║
║ Total Issues Found: 4 (1 High, 2 Medium, 1 Low)                     ║
╚═════════════════════════════════════════════════════════════════════╝

> src/auth.py:L45 - Security: Hardcoded password detected (High)
> src/utils.py:L12 - Complexity: Function 'parse' is too complex (Medium)
...
```

## CI/CD Integration Example

You can easily integrate the analyzer into a GitHub Actions workflow:

```yaml
name: Code Quality Check
on: [push, pull_request]

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Install uv
        run: curl -LsSf https://astral.sh/uv/install.sh | sh
      - name: Install dependencies
        run: uv sync
      - name: Run Code Analyzer (Offline Mode)
        run: uv run python src/main.py analyze src/ --no-llm --output report.json
      - name: Upload Report
        uses: actions/upload-artifact@v3
        with:
          name: analysis-report
          path: report.json
```

## Run Tests

```bash
uv run pytest tests/ -v
```
