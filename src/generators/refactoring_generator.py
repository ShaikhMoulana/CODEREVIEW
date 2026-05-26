"""
Refactoring Generator — LLM-powered code refactoring suggestions.
"""
from pathlib import Path
from src.config.models import LLMClient
from src.report.schema import FileReport

SYSTEM_PROMPT = """You are an expert polyglot developer. 
Refactor the provided source code to fix the listed issues.
Return ONLY the refactored code, no explanations."""


class RefactoringGenerator:
    """Generates refactored code using an LLM."""

    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    def generate(self, source_code: str, file_report: FileReport) -> str:
        """Return refactored source code."""
        if not file_report.issues:
            return source_code

        issues_text = "\n".join(
            f"- Line {i.line}: {i.message} (Suggestion: {i.suggestion})"
            for i in file_report.issues[:10]
        )

        user_prompt = f"""Refactor this {Path(file_report.file_path).suffix} file to fix the following issues:

Issues:
{issues_text}

Original code:
```
{source_code}
```

Return only the refactored code."""

        return self.llm.chat(SYSTEM_PROMPT, user_prompt)
