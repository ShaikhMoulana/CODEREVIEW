# Code Quality Report

**Project:** `tests\fixtures`  
**Generated:** 2026-05-26 13:40:24 UTC  
**Total Files:** 5  
**Total Issues:** 21

---

## `tests\fixtures\__init__.py`
*Issues: 0*

_No issues found._

---

## `tests\fixtures\sample_bad.java`
*Issues: 0*

_No issues found._

---

## `tests\fixtures\sample_bad.py`
*Issues: 16*

| # | Severity | Category | Line | Message |
|---|----------|----------|------|---------|
| 1 | 🟡 medium | complexity | 9 | Function 'process' has cyclomatic complexity 8 (rank B). Consider breaking it into smaller functions. |
| 2 | 🟡 medium | error-handling | 45 | Bare 'except:' clause catches all exceptions including SystemExit. |
| 3 | 🟡 medium | style | 9 | Unused argument 'data' |
| 4 | 🟡 medium | style | 9 | Unused argument 'extra' |
| 5 | 🟡 medium | style | 45 | No exception type(s) specified |
| 6 | 🟡 medium | duplication | 34 | Duplicate code block found at lines: L34, L35, L36 |
| 7 | 🟡 medium | duplication | 41 | Duplicate code block found at lines: L41, L42 |
| 8 | 🟢 low | documentation | 9 | 'process' is missing a docstring. |
| 9 | 🟢 low | documentation | 36 | 'run_cmd' is missing a docstring. |
| 10 | 🟢 low | documentation | 42 | 'divide' is missing a docstring. |
| 11 | 🟢 low | style | 15 | Use of 'print()' found. Prefer structured logging. |
| 12 | 🟢 low | style | 18 | Use of 'print()' found. Prefer structured logging. |
| 13 | 🟢 low | style | 21 | Use of 'print()' found. Prefer structured logging. |
| 14 | 🟢 low | style | 9 | Too many arguments (7/5) |
| 15 | 🟢 low | style | 10 | Comparison 'flag == True' should be 'flag is True' if checking for the singleton value True, or 'flag' if testing for truthiness |
| 16 | 🟢 low | style | 42 | Either all return statements in a function should return an expression, or none of them should. |

---

## `tests\fixtures\sample_complex.py`
*Issues: 3*

| # | Severity | Category | Line | Message |
|---|----------|----------|------|---------|
| 1 | 🔴 high | complexity | 6 | Function 'complex_router' has cyclomatic complexity 11 (rank C). Consider breaking it into smaller functions. |
| 2 | 🟢 low | style | 6 | Too many arguments (6/5) |
| 3 | 🟢 low | style | 6 | Too many branches (17/12) |

---

## `tests\fixtures\sample_good.py`
*Issues: 2*

| # | Severity | Category | Line | Message |
|---|----------|----------|------|---------|
| 1 | 🟡 medium | duplication | 6 | Duplicate code block found at lines: L6, L7 |
| 2 | 🟡 medium | duplication | 9 | Duplicate code block found at lines: L9, L10 |

---
