"""
Deduplicator — Remove duplicate issues from scanner results.
"""
from src.report.schema import Issue


def deduplicate_issues(issues: list[Issue]) -> list[Issue]:
    """Remove duplicate issues based on (file, line, rule, message)."""
    seen: set[tuple] = set()
    unique: list[Issue] = []
    for issue in issues:
        key = (issue.file, issue.line, issue.rule, issue.message[:80])
        if key not in seen:
            seen.add(key)
            unique.append(issue)
    return unique
