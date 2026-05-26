# End-to-End Workflow: Python Code Quality Analyzer

This document provides a high-level, step-by-step graphical representation of how the **Python Code Quality Analyzer** processes a codebase from start to finish. It is designed to be easily presented to upper management, stakeholders, or in technical interviews.

---

## 1. Executive Summary (For Non-Technical Stakeholders)

This simplified flow shows the business value and high-level process without technical jargon.

```mermaid
graph LR
    %% Styling for Executive View
    classDef step fill:#e3f2fd,stroke:#1565c0,stroke-width:2px,color:#000
    classDef ai fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#000
    classDef output fill:#fff3e0,stroke:#e65100,stroke-width:2px,color:#000

    A(fa:fa-code 1. Input Codebase):::step --> B(fa:fa-search 2. Automated Quality Audit):::step
    B --> C(fa:fa-robot 3. AI-Powered Fixes & Tests):::ai
    C --> D(fa:fa-file-alt 4. Executive Summary Report):::output
    
    %% Descriptions
    click A "Developer points the tool at their project"
    click B "Tool automatically checks for security risks, bugs, and sloppy code"
    click C "Artificial Intelligence suggests complete rewrites and writes missing tests"
    click D "Generates an easy-to-read JSON/Markdown report of project health"
```

---

## 2. Technical Architecture Block Diagram

```mermaid
graph TD
    %% Styling
    classDef user fill:#f9f,stroke:#333,stroke-width:2px,color:#000
    classDef input fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#000
    classDef analysis fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    classDef ai fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
    classDef output fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000

    User([User CLI / CI/CD]):::user --> CLI[CLI Entry Point (Typer + Rich)]:::input
    CLI --> Config[Load Configurations (.env, pydantic)]:::input
    Config --> ScannerEngine{Static Scanner Engine}:::analysis
    
    %% Parallel Scanners
    ScannerEngine --> |Syntax Tree| AST[AST Scanner]:::analysis
    ScannerEngine --> |Cyclomatic| CC[Complexity Scanner]:::analysis
    ScannerEngine --> |Vulnerabilities| SEC[Security Scanner]:::analysis
    ScannerEngine --> |PEP8| Style[Style Scanner]:::analysis
    ScannerEngine --> |Tokens| DUP[Duplication Scanner]:::analysis
    
    %% Aggregation
    AST --> PostProc
    CC --> PostProc
    SEC --> PostProc
    Style --> PostProc
    DUP --> PostProc
    
    PostProc[Post-Processing\nDeduplication & Prioritization]:::analysis --> AI_Gate{AI Enabled?}:::ai
    
    %% AI Pipeline
    AI_Gate -->|Yes| LLM[LLM Generator (OpenAI)]:::ai
    LLM --> |Prompts| RAG[(ChromaDB Vector Store)]:::ai
    RAG -.-> |Contextual Code Patterns| LLM
    LLM --> Refactor[Refactored Code Generation]:::ai
    LLM --> Tests[Pytest Suite Generation]:::ai
    
    Refactor --> Reporter
    Tests --> Reporter
    AI_Gate -->|No| Reporter
    
    %% Output
    Reporter[Report Aggregator]:::output --> JSON[JSON Report]:::output
    Reporter --> MD[Markdown Report]:::output
    JSON --> User
    MD --> User
```

---

## 3. Step-by-Step Execution Workflow

### Phase 1: Initialization & Discovery
1. **Trigger:** The user invokes the tool via CLI (e.g., `uv run python src/main.py analyze ./my_project`).
2. **Configuration:** The application reads environment variables (OpenAI keys, ChromaDB paths) using `pydantic-settings` to ensure the environment is correctly configured.
3. **File Discovery:** The tool recursively scans the target directory, ignoring virtual environments (`.venv`), cache folders (`__pycache__`), and respecting `.gitignore` rules to build a list of target `.py` files.

### Phase 2: Parallel Static Analysis
For each discovered Python file, the `QualityAnalyzer` orchestrates five specialized scanners:
- **AST Scanner:** Uses Python's built-in `ast` module to find structural anti-patterns (e.g., bare `except` blocks, overly complex comprehensions).
- **Complexity Scanner:** Leverages `radon` to calculate Cyclomatic Complexity, flagging functions that are too difficult to maintain.
- **Security Scanner:** Uses `bandit` to identify common security vulnerabilities (e.g., hardcoded passwords, dangerous `exec()` calls).
- **Style Scanner:** Integrates with `pylint` to enforce PEP8 standards and flag formatting violations.
- **Duplication Scanner:** Tokenizes the source code and hashes chunks to identify copy-pasted blocks of code across the project.

### Phase 3: Post-Processing & Consolidation
1. **Deduplication:** Overlapping issues reported by multiple scanners on the same line are merged into a single actionable item.
2. **Prioritization:** Issues are sorted by severity (`HIGH` -> `MEDIUM` -> `LOW`). Security flaws and high complexity are pushed to the top of the queue.
3. **Categorization:** Issues are grouped into logical buckets (Security, Maintenance, Style, Bug Risk).

### Phase 4: AI & RAG Integration (If Enabled)
1. **Context Retrieval (RAG):** The system connects to **ChromaDB** to index the file and optionally retrieve historical context or previously solved patterns.
2. **LLM Generation:** 
   - **Refactoring:** The top N most critical issues (configurable via `--max-issues`, default 10), along with the source code, are sent to an LLM (e.g., OpenAI `gpt-4o-mini` via LangChain). The LLM generates a complete, refactored version of the file fixing the issues.
   - **Test Generation:** A second LLM chain generates a comprehensive `pytest` suite for the file, including edge cases and mocks.

### Phase 5: Reporting & Output
1. **Data Aggregation:** The static analysis results, AI refactorings, and AI tests are compiled into a unified Pydantic schema (`AnalysisReport`).
2. **Console UI:** A beautiful `rich` terminal UI displays a high-level summary table of the scan.
3. **Export:** The full results are written to disk as either a structured `JSON` file (for CI/CD pipelines) or a readable `Markdown` file (for developers).

---

## 4. Error & Failure Flows

To ensure robustness, the system handles common failure modes gracefully:

- **Invalid or Missing API Key:** If `--no-llm` is not passed and the OpenAI API key is missing or invalid, the tool logs an authentication error and automatically falls back to Offline/Fast Mode, completing the static analysis without AI features.
- **ChromaDB Initialization Failure:** If the `.chroma` directory is corrupted or inaccessible, the vector database creation throws an exception. The tool will print a troubleshooting hint to delete `.chroma` and continue analysis without RAG context.
- **Syntax Errors in Target Files:** If a target `.py` file contains syntax errors preventing AST generation, the AST Scanner gracefully catches the `SyntaxError`, records a single high-severity parsing issue for that file, and skips the remaining scanners for that specific file. Analysis continues for the rest of the codebase.

---

## 5. Data Flow Sequence Diagram

```mermaid
sequenceDiagram
    actor Developer
    participant CLI as CLI (Typer)
    participant Analyzer as QualityAnalyzer
    participant Scanners as Static Scanners
    participant AI as LLMClient (OpenAI)
    participant Reporter as MarkdownReporter

    Developer->>CLI: `analyze src/`
    CLI->>Analyzer: Discover Files
    
    loop For each file
        Analyzer->>Scanners: Run AST, Security, Complexity, Style, Duplication
        Scanners-->>Analyzer: Return Raw Issues
        Analyzer->>Analyzer: Deduplicate & Sort by Severity
        
        opt LLM Enabled & Issues Found
            Analyzer->>AI: Send Code + Top Issues
            AI-->>Analyzer: Return Refactored Code
            Analyzer->>AI: Request Test Cases
            AI-->>Analyzer: Return Pytest Code
        end
    end
    
    Analyzer-->>CLI: Return Final `AnalysisReport`
    CLI->>Reporter: Generate Output
    Reporter-->>Developer: Output `report.md`
```
