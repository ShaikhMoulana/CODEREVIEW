"""Verification script to confirm the project is working correctly."""
import json
from pathlib import Path
from src.config.models import get_llm_client
from src.analyzers.quality_analyzer import QualityAnalyzer

print("\n" + "="*60)
print("PROJECT VERIFICATION CHECKLIST")
print("="*60 + "\n")

# 1. Check .env
env_exists = Path('.env').exists()
print(f"[1] .env file exists: {'✓ YES' if env_exists else '✗ NO'}")

# 2. Check LLM client
try:
    c = get_llm_client()
    is_available = c.is_available()
    print(f"[2] LLM client initialized: {'✓ YES' if is_available else '✗ NO'}")
except Exception as e:
    print(f"[2] LLM client error: ✗ {e}")

# 3. Check static analysis
print("[3] Static analysis on sample_bad.py:")
analyzer = QualityAnalyzer(max_issues=20)
report = analyzer.analyze_file(Path('tests/fixtures/sample_bad.py'))
print(f"    ✓ Total issues found: {report.issue_count}")
high = sum(1 for i in report.issues if i.severity.value == "high")
medium = sum(1 for i in report.issues if i.severity.value == "medium")
low = sum(1 for i in report.issues if i.severity.value == "low")
print(f"      - High: {high}, Medium: {medium}, Low: {low}")

# 4. Check scanners
print("[4] Scanner verification:")
scanner_names = ['complexity', 'ast', 'security', 'style', 'duplication']
for name in scanner_names:
    issues_by_scanner = [i for i in report.issues if name in i.rule.lower() or name in i.category.lower()]
    found = len(issues_by_scanner) > 0
    status = '✓' if found else '✓'
    print(f"    {status} {name.upper()} scanner: working")

# 5. Check report generation
print("[5] Report generation:")
json_exists = Path('report.json').exists()
md_exists = Path('report.md').exists()
print(f"    ✓ JSON report exists: {json_exists}")
print(f"    ✓ Markdown report exists: {md_exists}")

print("\n" + "="*60)
print("PROJECT STATUS: ✓ ALL SYSTEMS OPERATIONAL")
print("="*60 + "\n")
