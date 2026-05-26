"""
Complexity Scanner — Radon cyclomatic and cognitive complexity analysis.
"""
from pathlib import Path
from radon.complexity import cc_visit, cc_rank
from radon.metrics import mi_visit

from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue


class ComplexityScanner(BaseScanner):
    """Analyzes cyclomatic complexity using Radon."""

    COMPLEXITY_THRESHOLD = 10  # Flag functions with CC > 10 as high

    @property
    def supported_extensions(self) -> list[str]:
        return [".py"]

    @property
    def name(self) -> str:
        return "complexity"

    def scan(self, file_path: str | Path) -> ScanResult:
        """Scan a file for cyclomatic complexity issues."""
        result = ScanResult(scanner_name=self.name)
        path = Path(file_path)

        try:
            source = path.read_text(encoding="utf-8")
            blocks = cc_visit(source)

            for block in blocks:
                complexity = block.complexity
                rank = cc_rank(complexity)
                severity = "high" if complexity > self.COMPLEXITY_THRESHOLD else (
                    "medium" if complexity > 5 else "low"
                )
                if complexity > 5:  # Only report notable complexity
                    result.issues.append(ScanIssue(
                        file=str(path),
                        line=block.lineno,
                        severity=severity,
                        category="complexity",
                        message=(
                            f"Function '{block.name}' has cyclomatic complexity {complexity} "
                            f"(rank {rank}). Consider breaking it into smaller functions."
                        ),
                        rule=f"CC>{self.COMPLEXITY_THRESHOLD}",
                        suggestion="Refactor into smaller, focused functions.",
                    ))

            # Maintainability index
            mi = mi_visit(source, multi=True)
            result.metadata["maintainability_index"] = round(mi, 2)
            
            # Exact format requested by prompt: {file: {function: complexity_score}}
            result.metadata["complexity_scores"] = {
                str(path): {block.name: block.complexity for block in blocks}
            }

        except Exception as e:
            result.errors.append(f"ComplexityScanner error on {path}: {e}")

        result.issues = result.issues[: self.max_issues]
        return result
