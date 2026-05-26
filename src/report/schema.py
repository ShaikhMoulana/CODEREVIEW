"""
Report Schema — Pydantic models for Issue and Report.
"""
from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class Severity(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Category(str, Enum):
    COMPLEXITY = "complexity"
    SECURITY = "security"
    STYLE = "style"
    DOCUMENTATION = "documentation"
    DUPLICATION = "duplication"
    ERROR_HANDLING = "error-handling"
    OTHER = "other"


class Issue(BaseModel):
    file: str
    line: int = 0
    severity: Severity
    category: str
    message: str
    rule: str = ""
    suggestion: str = ""
    refactored_code: str = ""


class FileReport(BaseModel):
    file_path: str
    issues: list[Issue] = Field(default_factory=list)
    refactored_code: str = ""
    generated_tests: str = ""

    @property
    def issue_count(self) -> int:
        return len(self.issues)

    @property
    def high_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == Severity.HIGH)


class AnalysisReport(BaseModel):
    project_path: str
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    file_reports: list[FileReport] = Field(default_factory=list)
    summary: dict = Field(default_factory=dict)

    @property
    def total_issues(self) -> int:
        return sum(r.issue_count for r in self.file_reports)

    @property
    def total_files(self) -> int:
        return len(self.file_reports)
