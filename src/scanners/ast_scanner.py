"""
AST Scanner — Structural code analysis using Python's built-in AST module.
"""
import ast
from pathlib import Path

from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue


class ASTScanner(BaseScanner):
    """Inspects code structure via AST: missing docstrings, bare excepts, etc."""

    @property
    def supported_extensions(self) -> list[str]:
        return [".py"]

    @property
    def name(self) -> str:
        return "ast"

    def scan(self, file_path: str | Path) -> ScanResult:
        result = ScanResult(scanner_name=self.name)
        path = Path(file_path)

        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
        except SyntaxError as e:
            result.errors.append(f"Syntax error in {path}: {e}")
            return result

        for node in ast.walk(tree):
            # Missing docstrings on functions/classes
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if not (node.body and isinstance(node.body[0], ast.Expr) and
                        isinstance(node.body[0].value, ast.Constant)):
                    result.issues.append(ScanIssue(
                        file=str(path),
                        line=node.lineno,
                        severity="low",
                        category="documentation",
                        message=f"'{node.name}' is missing a docstring.",
                        rule="missing-docstring",
                        suggestion="Add a descriptive docstring.",
                    ))

            # Bare except clauses
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                result.issues.append(ScanIssue(
                    file=str(path),
                    line=node.lineno,
                    severity="medium",
                    category="error-handling",
                    message="Bare 'except:' clause catches all exceptions including SystemExit.",
                    rule="bare-except",
                    suggestion="Use 'except Exception as e:' or a more specific exception type.",
                ))

            # Use of print() (should use logging)
            if isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Name) and func.id == "print":
                    result.issues.append(ScanIssue(
                        file=str(path),
                        line=node.lineno,
                        severity="low",
                        category="style",
                        message="Use of 'print()' found. Prefer structured logging.",
                        rule="no-print",
                        suggestion="Replace with 'logger.info()' or 'logger.debug()'.",
                    ))

        result.issues = result.issues[: self.max_issues]
        return result
