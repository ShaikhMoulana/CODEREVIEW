"""
Test Generator — LLM-powered pytest test generation.
"""
from src.config.models import LLMClient

SYSTEM_PROMPT = """You are an expert polyglot test engineer.
Generate comprehensive automated test cases for the provided source code.
Return ONLY valid test code in the language's standard testing framework, no explanations."""


class TestGenerator:
    """Generates test cases based on the provided code."""
    __test__ = False

    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    def generate(self, source_code: str, file_path: str) -> str:
        """Return generated pytest test file content."""
        user_prompt = f"""Generate automated tests for this file: {file_path}

```
{source_code}
```

Include:
- Happy path tests
- Edge case tests  
- Error handling tests
Use standard test frameworks for the language (e.g. pytest for python, JUnit for Java, xUnit for C#)."""

        return self.llm.chat(SYSTEM_PROMPT, user_prompt)
