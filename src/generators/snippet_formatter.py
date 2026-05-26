"""
Snippet Formatter — Format code snippets for display.
"""
import re


def strip_markdown_fences(code: str) -> str:
    """Remove ```python ... ``` fences from LLM-generated output."""
    code = re.sub(r"^```[a-z]*\n?", "", code.strip())
    code = re.sub(r"\n?```$", "", code)
    return code.strip()


def truncate_code(code: str, max_lines: int = 100) -> str:
    """Truncate code to a maximum number of lines."""
    lines = code.splitlines()
    if len(lines) <= max_lines:
        return code
    return "\n".join(lines[:max_lines]) + f"\n# ... ({len(lines) - max_lines} more lines)"
