"""
JSON Reporter — Serialize AnalysisReport to JSON.
"""
import json
from pathlib import Path
from src.report.schema import AnalysisReport


def write_json_report(report: AnalysisReport, output_path: str | Path) -> None:
    """Write the analysis report to a JSON file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report.model_dump(mode="json"), f, indent=2, default=str)


def report_to_json_string(report: AnalysisReport) -> str:
    """Return the report as a JSON string."""
    return report.model_dump_json(indent=2)
