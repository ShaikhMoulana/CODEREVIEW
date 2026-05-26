"""
Security Scanner — Bandit-based security issue detection.
"""
import json
import sys
from pathlib import Path

from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue
from src.utils.exec import run_command

SEVERITY_MAP = {"HIGH": "high", "MEDIUM": "medium", "LOW": "low"}


class SecurityScanner(BaseScanner):
    """Runs Bandit to find security vulnerabilities."""

    @property
    def supported_extensions(self) -> list[str]:
        return [".py"]

    @property
    def name(self) -> str:
        return "security"

    def scan(self, file_path: str | Path) -> ScanResult:
        result = ScanResult(scanner_name=self.name)
        path = Path(file_path)

        cmd = [sys.executable, "-m", "bandit", "-f", "json", "-q", str(path)]
        exec_result = run_command(cmd)

        raw = exec_result.stdout.strip()
        if not raw:
            return result

        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            result.errors.append(f"SecurityScanner JSON parse error: {e}")
            return result

        for issue in data.get("results", []):
            result.issues.append(ScanIssue(
                file=str(path),
                line=issue.get("line_number", 0),
                severity=SEVERITY_MAP.get(issue.get("issue_severity", "LOW"), "low"),
                category="security",
                message=issue.get("issue_text", ""),
                rule=issue.get("test_id", ""),
                suggestion=issue.get("more_info", ""),
            ))

        result.metadata["bandit_metrics"] = data.get("metrics", {})
        result.issues = result.issues[: self.max_issues]
        return result
