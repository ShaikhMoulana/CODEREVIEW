"""
LLM Polyglot Scanner — Uses LLM to statically analyze non-Python source code.
"""
import json
from pathlib import Path
from src.scanners.base_scanner import BaseScanner, ScanResult, ScanIssue
from src.config.models import LLMClient
from src.utils.file_utils import read_file


SYSTEM_PROMPT = """You are an expert polyglot code reviewer.
Analyze the provided source code for bugs, security vulnerabilities, and bad practices.
Return a JSON array of issues. Do not include markdown code fences, only return raw JSON.
Format:
[
  {
    "line": 10,
    "severity": "high",  // high, medium, low
    "category": "security", // security, style, complexity, bug
    "message": "Description of the issue",
    "rule": "RuleName",
    "suggestion": "How to fix it"
  }
]
If no issues are found, return []."""


class LLMPolyglotScanner(BaseScanner):
    """Uses LLM to scan files that don't have dedicated static scanners."""

    def __init__(self, llm_client: LLMClient, max_issues: int = 20):
        super().__init__(max_issues=max_issues)
        self.llm = llm_client

    @property
    def supported_extensions(self) -> list[str]:
        return [".java", ".cs", ".c", ".cpp", ".js", ".ts"]

    @property
    def name(self) -> str:
        return "llm_polyglot"

    def scan(self, file_path: str | Path) -> ScanResult:
        result = ScanResult(scanner_name=self.name)
        
        try:
            source_code = read_file(file_path)
            if not source_code.strip():
                return result
                
            # Limit context to avoid huge files blowing up the context window
            lines = source_code.splitlines()
            if len(lines) > 500:
                source_code = "\\n".join(lines[:500]) + "\\n// Truncated..."

            user_prompt = f"File: {file_path}\\n\\n```\\n{source_code}\\n```\\nAnalyze this code."
            
            response = self.llm.chat(SYSTEM_PROMPT, user_prompt)
            
            # Clean up potential markdown fences
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:]
            if response.startswith("```"):
                response = response[3:]
            if response.endswith("```"):
                response = response[:-3]
                
            issues_data = json.loads(response.strip())
            
            for item in issues_data[:self.max_issues]:
                result.issues.append(
                    ScanIssue(
                        file=str(file_path),
                        line=int(item.get("line", 1)),
                        severity=item.get("severity", "medium").lower(),
                        category=item.get("category", "bug"),
                        message=item.get("message", "Unknown issue"),
                        rule=item.get("rule", "AI_SCAN"),
                        suggestion=item.get("suggestion", ""),
                    )
                )
                
        except Exception as e:
            result.errors.append(f"LLM scan failed: {str(e)}")
            
        return result
