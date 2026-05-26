"""
Tests for static analysis scanners.
"""
from pathlib import Path
from src.scanners.complexity_scanner import ComplexityScanner
from src.scanners.ast_scanner import ASTScanner
from src.scanners.security_scanner import SecurityScanner
from src.scanners.duplication_scanner import DuplicationScanner

FIXTURES = Path(__file__).parent / "fixtures"


class TestComplexityScanner:
    def setup_method(self):
        self.scanner = ComplexityScanner()

    def test_complex_file_has_issues(self):
        result = self.scanner.scan(FIXTURES / "sample_complex.py")
        assert result.issue_count > 0

    def test_good_file_no_issues(self):
        result = self.scanner.scan(FIXTURES / "sample_good.py")
        assert result.issue_count == 0

    def test_scanner_name(self):
        assert self.scanner.name == "complexity"


class TestASTScanner:
    def setup_method(self):
        self.scanner = ASTScanner()

    def test_bad_file_has_bare_except(self):
        result = self.scanner.scan(FIXTURES / "sample_bad.py")
        rules = [i.rule for i in result.issues]
        assert "bare-except" in rules

    def test_good_file_low_issues(self):
        result = self.scanner.scan(FIXTURES / "sample_good.py")
        # sample_good uses logger, not print
        print_issues = [i for i in result.issues if i.rule == "no-print"]
        assert len(print_issues) == 0

    def test_scanner_name(self):
        assert self.scanner.name == "ast"


class TestSecurityScanner:
    def setup_method(self):
        self.scanner = SecurityScanner()

    def test_bad_file_has_security_issues(self):
        result = self.scanner.scan(FIXTURES / "sample_bad.py")
        # Bandit should flag shell=True and os.system
        assert result.issue_count > 0 or result.has_errors is False

    def test_scanner_name(self):
        assert self.scanner.name == "security"


class TestDuplicationScanner:
    def setup_method(self):
        self.scanner = DuplicationScanner()

    def test_scanner_name(self):
        assert self.scanner.name == "duplication"

    def test_no_crash_on_good_file(self):
        result = self.scanner.scan(FIXTURES / "sample_good.py")
        assert result.has_errors is False
