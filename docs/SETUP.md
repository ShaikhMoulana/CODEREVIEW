# Setup Guide

## Prerequisites
- Python 3.10+
- [uv](https://docs.astral.sh/uv/) package manager
- **OpenAI API Key**: Required for LLM-based refactoring and test generation.

## Installation

```bash
# Clone the repo
git clone <your-repo-url> python-code-quality-analyzer
cd python-code-quality-analyzer

# Create virtual environment and install all dependencies
uv sync --all-extras

# Copy and configure environment
# For Windows CMD:
copy .env.example .env
# For Linux/macOS/PowerShell:
cp .env.example .env

# Edit .env and add your OPENAI_API_KEY
```

> **Note on ChromaDB:** The vector index is automatically initialized and created locally in the `.chroma` directory on the first run. No manual seed step is required.

## Verify Installation

```bash
uv run python -c "import langchain; print('OK - langchain:', langchain.__version__)"
uv run python src/main.py --help
```

## Troubleshooting

- **Missing API Key:** If you encounter authentication errors with OpenAI, ensure that `OPENAI_API_KEY` is correctly set in your `.env` file.
- **ChromaDB Path Issues:** If the vector database fails to initialize or gets corrupted, try deleting the `.chroma` directory (or the path defined for Chroma in your environment) to force a fresh index creation.
- **Missing Dependencies:** Ensure `uv sync` completed successfully. If not, try deleting the `.venv` directory and running `uv sync --all-extras` again.
