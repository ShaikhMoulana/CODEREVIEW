"""
Markdown Reporter — Serialize AnalysisReport to Markdown.
"""
from pathlib import Path
from src.report.schema import AnalysisReport, Severity

SEVERITY_ICON = {
    Severity.HIGH: "🔴",
    Severity.MEDIUM: "🟡",
    Severity.LOW: "🟢",
}


def report_to_markdown(report: AnalysisReport) -> str:
    """Convert an AnalysisReport to a Markdown string."""
    lines = [
        "# Code Quality Report",
        "",
        f"**Project:** `{report.project_path}`  ",
        f"**Generated:** {report.generated_at.strftime('%Y-%m-%d %H:%M:%S')} UTC  ",
        f"**Total Files:** {report.total_files}  ",
        f"**Total Issues:** {report.total_issues}",
        "",
        "---",
        "",
    ]

    for file_report in report.file_reports:
        lines.append(f"## `{file_report.file_path}`")
        lines.append(f"*Issues: {file_report.issue_count}*")
        lines.append("")

        if not file_report.issues:
            lines.append("_No issues found._")
        else:
            lines.append("| # | Severity | Category | Line | Message |")
            lines.append("|---|----------|----------|------|---------|")
            for i, issue in enumerate(file_report.issues, 1):
                icon = SEVERITY_ICON.get(issue.severity, "")
                lines.append(
                    f"| {i} | {icon} {issue.severity.value} | {issue.category} "
                    f"| {issue.line} | {issue.message} |"
                )

        if file_report.refactored_code:
            lines += ["", "### Refactored Code", "```python", file_report.refactored_code, "```"]

        if file_report.generated_tests:
            lines += ["", "### Generated Tests", "```python", file_report.generated_tests, "```"]

        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def write_markdown_report(report: AnalysisReport, output_path: str | Path) -> None:
    """Write the report as a Markdown file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report_to_markdown(report), encoding="utf-8")
