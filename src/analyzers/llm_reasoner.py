"""
LLM Reasoner — Uses LangChain + OpenAI to reason about code issues.
"""
from src.report.schema import FileReport
from src.config.models import LLMClient

SYSTEM_PROMPT = """You are an expert Python code reviewer. 
Given a list of issues found in a Python file, provide:
1. A brief overall assessment
2. The top 3 most critical issues to fix first
3. Suggested refactoring strategy

Be concise and actionable."""


class LLMReasoner:
    """Uses an LLM to add deeper analysis to scan results."""

    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    def reason_about_file(self, file_report: FileReport, source_code: str) -> str:
        """Return LLM analysis for a file's issues."""
        if not file_report.issues:
            return "No issues found. Code looks clean."

        issues_text = "\n".join(
            f"- [{i.severity.value.upper()}] Line {i.line}: {i.message}"
            for i in file_report.issues[:10]
        )

        user_prompt = f"""File: {file_report.file_path}

Issues found:
{issues_text}

Source code (first 50 lines):
```python
{chr(10).join(source_code.splitlines()[:50])}
```

Provide your expert analysis."""

        return self.llm.chat(SYSTEM_PROMPT, user_prompt)
