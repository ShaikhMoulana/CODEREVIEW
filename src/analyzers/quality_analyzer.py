"""
Quality Analyzer — Aggregates results from all scanners.
"""
from pathlib import Path
from src.scanners.base_scanner import ScanResult
from src.scanners.complexity_scanner import ComplexityScanner
from src.scanners.ast_scanner import ASTScanner
from src.scanners.security_scanner import SecurityScanner
from src.scanners.style_scanner import StyleScanner
from src.scanners.duplication_scanner import DuplicationScanner
from src.report.schema import Issue, FileReport, Severity


from src.config.models import LLMClient
from src.scanners.llm_polyglot_scanner import LLMPolyglotScanner


class QualityAnalyzer:
    """Runs all scanners on a file and aggregates issues."""

    def __init__(self, max_issues: int = 20, llm_client: LLMClient | None = None):
        self.scanners = [
            ComplexityScanner(max_issues=max_issues),
            ASTScanner(max_issues=max_issues),
            SecurityScanner(max_issues=max_issues),
            StyleScanner(max_issues=max_issues),
            DuplicationScanner(max_issues=max_issues),
        ]
        
        if llm_client and llm_client.is_available():
            self.scanners.append(LLMPolyglotScanner(llm_client, max_issues=max_issues))

    def analyze_file(self, file_path: str | Path) -> FileReport:
        """Run all scanners on a single file and return a FileReport."""
        all_issues: list[Issue] = []

        for scanner in self.scanners:
            if Path(file_path).suffix not in scanner.supported_extensions:
                continue

            result: ScanResult = scanner.scan(file_path)
            for scan_issue in result.issues:
                all_issues.append(Issue(
                    file=scan_issue.file,
                    line=scan_issue.line,
                    severity=Severity(scan_issue.severity),
                    category=scan_issue.category,
                    message=scan_issue.message,
                    rule=scan_issue.rule,
                    suggestion=scan_issue.suggestion,
                ))

        return FileReport(file_path=str(file_path), issues=all_issues)

    def analyze_files(self, file_paths: list[str | Path]) -> list[FileReport]:
        """Analyze multiple files."""
        return [self.analyze_file(fp) for fp in file_paths]
