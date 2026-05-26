"""
Priority — Assign priority scores to issues.
"""
from src.report.schema import Issue, Severity

PRIORITY_WEIGHTS = {Severity.HIGH: 3, Severity.MEDIUM: 2, Severity.LOW: 1}


def sort_by_priority(issues: list[Issue]) -> list[Issue]:
    """Return issues sorted by severity (high first)."""
    return sorted(issues, key=lambda i: PRIORITY_WEIGHTS.get(i.severity, 0), reverse=True)


def get_priority_label(issue: Issue) -> str:
    """Return a human-readable priority label."""
    return {Severity.HIGH: "P1-Critical", Severity.MEDIUM: "P2-Important", Severity.LOW: "P3-Minor"}.get(
        issue.severity, "P3-Minor"
    )
