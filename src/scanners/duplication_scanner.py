"""
Duplication Scanner — Detects repeated code blocks via token hashing.
"""
import hashlib
from pathlib import Path
from collections import defaultdict

from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue


def _chunk_lines(lines: list[str], chunk_size: int = 6) -> list[tuple[int, str]]:
    """Yield (start_line, chunk_text) for a sliding window of lines."""
    chunks = []
    for i in range(len(lines) - chunk_size + 1):
        chunk = "".join(lines[i: i + chunk_size]).strip()
        if chunk:
            chunks.append((i + 1, chunk))
    return chunks


class DuplicationScanner(BaseScanner):
    """Detects duplicate code blocks within a file."""

    CHUNK_SIZE = 6  # lines per chunk

    @property
    def supported_extensions(self) -> list[str]:
        return [".py"]

    @property
    def name(self) -> str:
        return "duplication"

    def scan(self, file_path: str | Path) -> ScanResult:
        result = ScanResult(scanner_name=self.name)
        path = Path(file_path)

        try:
            lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        except Exception as e:
            result.errors.append(f"DuplicationScanner read error: {e}")
            return result

        chunks = _chunk_lines(lines, self.CHUNK_SIZE)
        seen: dict[str, list[int]] = defaultdict(list)

        for start_line, chunk in chunks:
            h = hashlib.md5(chunk.encode()).hexdigest()
            seen[h].append(start_line)

        for h, lines_list in seen.items():
            if len(lines_list) > 1:
                locations = ", ".join(f"L{line_no}" for line_no in lines_list)
                result.issues.append(ScanIssue(
                    file=str(path),
                    line=lines_list[0],
                    severity="medium",
                    category="duplication",
                    message=f"Duplicate code block found at lines: {locations}",
                    rule="duplicate-code",
                    suggestion="Extract the repeated block into a shared helper function.",
                ))

        result.issues = result.issues[: self.max_issues]
        return result
