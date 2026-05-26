# Architecture Overview

## Project: Python Code Quality Analyzer

```text
┌─────────────────────────────────────────────────────┐
│                    CLI (main.py)                     │
│                   Typer + Rich UI                    │
└───────────────────┬─────────────────────────────────┘
                    │
        ┌───────────▼───────────┐
        │   QualityAnalyzer     │  ← aggregates all scanners
        └───────────┬───────────┘
                    │
    ┌───────────────┼────────────────────────────────────────┐
    ▼               ▼                      ▼                 ▼
ComplexityScanner  ASTScanner       SecurityScanner   StyleScanner
(Radon)           (built-in ast)    (Bandit)          (Pylint)
                                                      DuplicationScanner
                                                      (hash-based)

                    │
        ┌───────────▼───────────┐
        │   Post-Processing     │
        │  dedup / priority /   │
        │  categorize           │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │     LLM Reasoning     │  ← OpenAI via LangChain
        │  RefactoringGenerator │
        │  TestGenerator        │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │    RAG Engine         │  ← ChromaDB + embeddings
        │  Indexer / Retriever  │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │    Report Output      │
        │  JSON / Markdown      │
        └───────────────────────┘
```

## Core Data Schema

The `AnalysisReport` Pydantic model is the unified output format consolidating static analysis, refactoring, and test generation.

```mermaid
classDiagram
    class AnalysisReport {
        +String project_path
        +List~FileReport~ file_reports
        +dict summary_stats
        +datetime generated_at
    }
    class FileReport {
        +String file_path
        +List~Issue~ issues
        +String refactored_code
        +String test_code
    }
    class Issue {
        +String scanner_name
        +String severity
        +int line_number
        +String description
        +String category
    }
    AnalysisReport --> "1..*" FileReport
    FileReport --> "0..*" Issue
```

## Key Design Decisions

- **Scanners** are stateless and implement `BaseScanner` for easy extension. They target Python files specifically.
- **LLM clients** are abstracted behind `LLMClient` — swap OpenAI for any other provider.
- **RAG Engine:** The Vector Store (ChromaDB) indexes previous code issues, historical fixes, and coding patterns in the workspace. It retrieves contextual solutions by comparing current AST/code chunks against the embedded knowledge base via cosine similarity before generating refactored code.
- **Reports** use Pydantic models for type-safe serialization to JSON/Markdown.

## Core Dependencies

| Component | Technology | Role |
| :--- | :--- | :--- |
| **LLM Orchestration** | `langchain` (0.3.x) | Manages LLM chains, prompts, and retrieval |
| **Vector Store** | `chromadb` (0.4.14+) | Stores and queries code embeddings for RAG |
| **Complexity Analysis** | `radon` (6.0+) | Calculates Cyclomatic Complexity metrics |
| **Security Scanning** | `bandit` (1.7+) | Identifies security vulnerabilities in Python code |
| **Style & Linting** | `pylint` (3.0+) | Enforces PEP8 standards |
| **CLI & UI** | `typer` + `rich` | Command-line interface and terminal formatting |
