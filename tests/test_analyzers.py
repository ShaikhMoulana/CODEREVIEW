"""
Tests for analyzers.
"""
from pathlib import Path
from src.analyzers.quality_analyzer import QualityAnalyzer
from src.analyzers.deduplicator import deduplicate_issues
from src.analyzers.priority import sort_by_priority
from src.analyzers.categorizer import categorize_issues
from src.report.schema import Issue, Severity

FIXTURES = Path(__file__).parent / "fixtures"


class TestQualityAnalyzer:
    def setup_method(self):
        self.analyzer = QualityAnalyzer(max_issues=20)

    def test_analyze_bad_file(self):
        report = self.analyzer.analyze_file(FIXTURES / "sample_bad.py")
        assert report.issue_count > 0

    def test_analyze_returns_file_report(self):
        report = self.analyzer.analyze_file(FIXTURES / "sample_good.py")
        assert report.file_path.endswith("sample_good.py")


class TestDeduplicator:
    def test_removes_duplicates(self):
        issue = Issue(file="a.py", line=1, severity=Severity.HIGH, category="style", message="msg", rule="R001")
        issues = [issue, issue, issue]
        result = deduplicate_issues(issues)
        assert len(result) == 1

    def test_keeps_unique_issues(self):
        i1 = Issue(file="a.py", line=1, severity=Severity.HIGH, category="style", message="msg1", rule="R001")
        i2 = Issue(file="a.py", line=2, severity=Severity.LOW, category="style", message="msg2", rule="R002")
        result = deduplicate_issues([i1, i2])
        assert len(result) == 2


class TestPriority:
    def test_sorts_high_first(self):
        low = Issue(file="a.py", line=1, severity=Severity.LOW, category="style", message="low")
        high = Issue(file="a.py", line=2, severity=Severity.HIGH, category="security", message="high")
        result = sort_by_priority([low, high])
        assert result[0].severity == Severity.HIGH


class TestCategorizer:
    def test_groups_by_category(self):
        i1 = Issue(file="a.py", line=1, severity=Severity.HIGH, category="security", message="s")
        i2 = Issue(file="a.py", line=2, severity=Severity.LOW, category="style", message="s")
        result = categorize_issues([i1, i2])
        assert "security" in result
        assert "style" in result
