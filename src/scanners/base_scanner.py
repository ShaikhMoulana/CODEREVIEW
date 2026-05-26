"""
Base Scanner — Abstract base class for all static analysis scanners.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ScanIssue:
    """Represents a single issue found by a scanner."""
    file: str
    line: int
    severity: str          # "high", "medium", "low"
    category: str          # e.g. "complexity", "security", "style"
    message: str
    rule: str = ""
    suggestion: str = ""


@dataclass
class ScanResult:
    """Aggregated result from a single scanner run."""
    scanner_name: str
    issues: list[ScanIssue] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)

    @property
    def issue_count(self) -> int:
        return len(self.issues)

    @property
    def has_errors(self) -> bool:
        return bool(self.errors)


class BaseScanner(ABC):
    """Abstract base class for all scanners."""

    def __init__(self, max_issues: int = 20):
        self.max_issues = max_issues

    @property
    @abstractmethod
    def supported_extensions(self) -> list[str]:
        """Return a list of file extensions this scanner supports (e.g., ['.py'])."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Scanner name."""

    @abstractmethod
    def scan(self, file_path: str | Path) -> ScanResult:
        """Scan a single file and return a ScanResult."""

    def scan_files(self, file_paths: list[str | Path]) -> list[ScanResult]:
        """Scan multiple files and return a list of ScanResults."""
        return [self.scan(fp) for fp in file_paths]
