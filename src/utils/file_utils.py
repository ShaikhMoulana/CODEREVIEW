"""
File utilities — File I/O helpers.
"""
from pathlib import Path
from typing import Iterator


SUPPORTED_EXTENSIONS = {".py", ".java", ".cs", ".c", ".cpp", ".js", ".ts"}

def find_source_files(path: str | Path, recursive: bool = True) -> list[Path]:
    """Return all supported source files under the given path."""
    p = Path(path)
    if p.is_file() and p.suffix in SUPPORTED_EXTENSIONS:
        return [p]
    
    files = []
    pattern = "**/*" if recursive else "*"
    for file_path in p.glob(pattern):
        if file_path.is_file() and file_path.suffix in SUPPORTED_EXTENSIONS:
            files.append(file_path)
            
    return sorted(files)


def read_file(path: str | Path) -> str:
    """Read and return file content as a string."""
    return Path(path).read_text(encoding="utf-8")


def write_file(path: str | Path, content: str) -> None:
    """Write content to file, creating parent directories if needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def iter_source_files(path: str | Path) -> Iterator[Path]:
    """Yield source files one at a time (memory-efficient)."""
    yield from find_source_files(path)
