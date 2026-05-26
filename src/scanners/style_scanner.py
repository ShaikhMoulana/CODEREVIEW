"""
Style Scanner — Pylint-based style and code quality checks.
"""
import json
import sys
from pathlib import Path

from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue
from src.utils.exec import run_command

PYLINT_SEVERITY_MAP = {
    "E": "high",    # Error
    "W": "medium",  # Warning
    "C": "low",     # Convention
    "R": "low",     # Refactor
    "F": "high",    # Fatal
}


class StyleScanner(BaseScanner):
    """Runs Pylint to detect style and convention violations."""

    @property
    def supported_extensions(self) -> list[str]:
        return [".py"]

    @property
    def name(self) -> str:
        return "style"

    def scan(self, file_path: str | Path) -> ScanResult:
        result = ScanResult(scanner_name=self.name)
        path = Path(file_path)

        cmd = [
            sys.executable, "-m", "pylint",
            "--output-format=json",
            "--disable=C0114,C0115,C0116",  # suppress docstring warnings (handled by AST scanner)
            str(path),
        ]
        exec_result = run_command(cmd)

        raw = exec_result.stdout.strip()
        if not raw:
            return result

        try:
            messages = json.loads(raw)
        except json.JSONDecodeError as e:
            result.errors.append(f"StyleScanner JSON parse error: {e}")
            return result

        for msg in messages:
            msg_type = msg.get("type", "C")[0].upper()
            result.issues.append(ScanIssue(
                file=str(path),
                line=msg.get("line", 0),
                severity=PYLINT_SEVERITY_MAP.get(msg_type, "low"),
                category="style",
                message=msg.get("message", ""),
                rule=msg.get("message-id", ""),
                suggestion=msg.get("symbol", ""),
            ))

        result.issues = result.issues[: self.max_issues]
        return result
