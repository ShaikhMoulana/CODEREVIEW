"""
Report utilities — Formatting helpers.
"""
from src.report.schema import AnalysisReport


def summarize_report(report: AnalysisReport) -> dict:
    """Return a summary dict of issue counts by severity and category."""
    summary: dict = {"high": 0, "medium": 0, "low": 0, "by_category": {}}
    for fr in report.file_reports:
        for issue in fr.issues:
            summary[issue.severity.value] += 1
            cat = issue.category
            summary["by_category"][cat] = summary["by_category"].get(cat, 0) + 1
    return summary
