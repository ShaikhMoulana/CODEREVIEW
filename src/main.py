"""
main.py — CLI entry point using Typer.
"""
import sys
from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, TextColumn

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.utils.file_utils import find_source_files, read_file
from src.config.models import get_llm_client
from src.generators.refactoring_generator import RefactoringGenerator
from src.generators.test_generator import TestGenerator
from src.generators.snippet_formatter import strip_markdown_fences
from src.analyzers.quality_analyzer import QualityAnalyzer
from src.analyzers.deduplicator import deduplicate_issues
from src.analyzers.priority import sort_by_priority
from src.report.schema import AnalysisReport
from src.report.json_reporter import write_json_report
from src.report.markdown_reporter import write_markdown_report
from src.report.utils import summarize_report

app = typer.Typer(
    name="analyzer",
    help="AI-powered Polyglot code quality analyzer with refactoring suggestions.",
    add_completion=False,
)
console = Console()


@app.command()
def analyze(
    path: str = typer.Argument(..., help="Path to a source file or directory to analyze"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output file path (.json or .md)"),
    max_issues: int = typer.Option(20, "--max-issues", help="Max issues per file"),
    no_llm: bool = typer.Option(False, "--no-llm", help="Skip LLM analysis (faster, offline)"),
):
    """Analyze code quality and generate a report."""

    target = Path(path)

    if not target.exists():
        console.print(f"[red]Error:[/red] Path '{path}' does not exist.")
        raise typer.Exit(1)

    # Discover files
    files = find_source_files(target)
    if not files:
        console.print(f"[yellow]No supported source files found in '{path}'.[/yellow]")
        raise typer.Exit(0)

    console.print("\n[bold cyan]Polyglot Code Quality Analyzer[/bold cyan]")
    console.print(f"Scanning [bold]{len(files)}[/bold] file(s) in [bold]{path}[/bold]\n")

    # Initialize LLM
    llm_client = None
    refactor_gen = None
    test_gen = None
    if not no_llm:
        try:
            llm_client = get_llm_client()
            if llm_client.is_available():
                refactor_gen = RefactoringGenerator(llm_client)
                test_gen = TestGenerator(llm_client)
            else:
                console.print("[yellow]Warning:[/yellow] LLM API key missing. Skipping AI generation.")
        except Exception as e:
            llm_client = None
            console.print(f"[yellow]Warning:[/yellow] LLM setup failed: {e}. Skipping AI generation.")

    analyzer = QualityAnalyzer(max_issues=max_issues, llm_client=llm_client if not no_llm else None)
    file_reports = []

    with Progress(TextColumn("[progress.description]{task.description}"), console=console) as progress:
        task = progress.add_task("Analyzing...", total=len(files))
        for f in files:
            progress.update(task, description=f"Scanning {f.name}...")
            report = analyzer.analyze_file(f)
            report.issues = deduplicate_issues(report.issues)
            report.issues = sort_by_priority(report.issues)
            
            # Use LLM to generate refactored code and tests
            if refactor_gen and test_gen:
                progress.update(task, description=f"Generating AI refactoring for {f.name}...")
                source_code = read_file(f)
                
                if report.issues:
                    refactored = refactor_gen.generate(source_code, report)
                    report.refactored_code = strip_markdown_fences(refactored)
                
                tests = test_gen.generate(source_code, str(f))
                report.generated_tests = strip_markdown_fences(tests)

            file_reports.append(report)
            progress.advance(task)

    analysis = AnalysisReport(project_path=str(target), file_reports=file_reports)
    analysis.summary = summarize_report(analysis)

    # Print summary table
    table = Table(title="Analysis Summary", show_header=True, header_style="bold magenta")
    table.add_column("File", style="cyan")
    table.add_column("Issues", justify="right")
    table.add_column("High", justify="right", style="red")
    table.add_column("Medium", justify="right", style="yellow")
    table.add_column("Low", justify="right", style="green")

    for fr in analysis.file_reports:
        high = sum(1 for i in fr.issues if i.severity.value == "high")
        med = sum(1 for i in fr.issues if i.severity.value == "medium")
        low = sum(1 for i in fr.issues if i.severity.value == "low")
        table.add_row(Path(fr.file_path).name, str(fr.issue_count), str(high), str(med), str(low))

    console.print(table)
    console.print(f"\n[bold]Total issues:[/bold] {analysis.total_issues}")

    # Write report
    if output:
        out_path = Path(output)
        if out_path.suffix == ".json":
            write_json_report(analysis, out_path)
        else:
            write_markdown_report(analysis, out_path)
        console.print(f"\n[green]Report saved to:[/green] {output}")


@app.command()
def version():
    """Show the analyzer version."""
    console.print("[bold]Polyglot Code Quality Analyzer[/bold] v1.1.0")


if __name__ == "__main__":
    app()
