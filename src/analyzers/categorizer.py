"""
Categorizer — Groups issues by category.
"""
from collections import defaultdict
from src.report.schema import Issue


def categorize_issues(issues: list[Issue]) -> dict[str, list[Issue]]:
    """Return issues grouped by category."""
    groups: dict[str, list[Issue]] = defaultdict(list)
    for issue in issues:
        groups[issue.category].append(issue)
    return dict(groups)
