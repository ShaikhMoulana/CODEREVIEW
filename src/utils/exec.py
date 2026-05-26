"""
Exec utilities — Subprocess execution helpers.
"""
import subprocess
from dataclasses import dataclass


@dataclass
class ExecResult:
    returncode: int
    stdout: str
    stderr: str

    @property
    def success(self) -> bool:
        return self.returncode == 0


def run_command(cmd: list[str], cwd: str | None = None, timeout: int = 60) -> ExecResult:
    """Run a subprocess command and return the result."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=cwd,
            timeout=timeout,
        )
        return ExecResult(
            returncode=result.returncode,
            stdout=result.stdout,
            stderr=result.stderr,
        )
    except subprocess.TimeoutExpired:
        return ExecResult(returncode=-1, stdout="", stderr=f"Command timed out after {timeout}s")
    except FileNotFoundError as e:
        return ExecResult(returncode=-1, stdout="", stderr=str(e))
