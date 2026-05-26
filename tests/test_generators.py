"""
Tests for code generators.
"""
from unittest.mock import MagicMock
from src.generators.refactoring_generator import RefactoringGenerator
from src.generators.test_generator import TestGenerator
from src.generators.snippet_formatter import strip_markdown_fences, truncate_code
from src.report.schema import FileReport, Issue, Severity


def make_mock_llm(return_value: str = "def foo(): pass"):
    llm = MagicMock()
    llm.chat.return_value = return_value
    return llm


class TestRefactoringGenerator:
    def test_returns_source_when_no_issues(self):
        gen = RefactoringGenerator(make_mock_llm())
        report = FileReport(file_path="a.py", issues=[])
        result = gen.generate("original code", report)
        assert result == "original code"

    def test_calls_llm_when_issues_exist(self):
        llm = make_mock_llm("refactored")
        gen = RefactoringGenerator(llm)
        issue = Issue(file="a.py", line=1, severity=Severity.HIGH, category="style", message="msg")
        report = FileReport(file_path="a.py", issues=[issue])
        result = gen.generate("original", report)
        assert result == "refactored"
        llm.chat.assert_called_once()


class TestTestGenerator:
    def test_generates_tests(self):
        llm = make_mock_llm("def test_foo(): assert True")
        gen = TestGenerator(llm)
        result = gen.generate("def foo(): return 1", "foo.py")
        assert "test" in result.lower()


class TestSnippetFormatter:
    def test_strips_fences(self):
        code = "```python\ndef foo():\n    pass\n```"
        assert strip_markdown_fences(code) == "def foo():\n    pass"

    def test_truncates_long_code(self):
        code = "\n".join(f"line{i}" for i in range(200))
        result = truncate_code(code, max_lines=10)
        assert "190 more lines" in result
