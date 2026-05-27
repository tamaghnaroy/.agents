#!/usr/bin/env python3
"""
Prompt Refiner - A CLI tool for refining and improving prompt files.

This tool analyzes prompt files and applies best practices to improve their
structure, clarity, and effectiveness while preserving the original intent.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class QualityChecker:
    """Validates prompt quality and identifies issues."""

    def __init__(self):
        self.issues = []

    def check(self, content: str) -> List[Dict[str, str]]:
        """Check prompt for quality issues."""
        self.issues = []

        if not content.strip():
            self.issues.append({
                "type": "empty",
                "severity": "error",
                "message": "Prompt is empty"
            })

        lines = content.split('\n')
        if len(lines) < 3:
            self.issues.append({
                "type": "length",
                "severity": "warning",
                "message": f"Prompt is very short ({len(lines)} lines)"
            })

        if not content.startswith('#'):
            self.issues.append({
                "type": "structure",
                "severity": "warning",
                "message": "Prompt should start with a heading (# Title)"
            })

        if 'description' not in content.lower() and '##' in content:
            self.issues.append({
                "type": "structure",
                "severity": "info",
                "message": "Consider adding a Description section"
            })

        if 'requirement' not in content.lower() and 'goal' not in content.lower():
            self.issues.append({
                "type": "completeness",
                "severity": "info",
                "message": "Consider adding Requirements or Goal section"
            })

        return self.issues


class PatternMatcher:
    """Matches prompts against known best practice patterns."""

    PATTERNS = {
        "skill": {
            "required_sections": ["description", "features", "usage"],
            "recommended_sections": ["requirements", "goal", "examples", "architecture"],
            "frontmatter": True
        },
        "agent": {
            "required_sections": ["role", "current role"],
            "recommended_sections": ["requirements", "goal", "constraints"],
            "frontmatter": False
        },
        "workflow": {
            "required_sections": ["steps", "process"],
            "recommended_sections": ["prerequisites", "expected output", "error handling"],
            "frontmatter": False
        }
    }

    def match(self, content: str) -> Dict[str, any]:
        """Determine which pattern the prompt matches."""
        content_lower = content.lower()

        for pattern_name, pattern_spec in self.PATTERNS.items():
            score = 0

            for section in pattern_spec.get("required_sections", []):
                if section in content_lower:
                    score += 2

            for section in pattern_spec.get("recommended_sections", []):
                if section in content_lower:
                    score += 1

            if score > 0:
                return {
                    "pattern": pattern_name,
                    "score": score,
                    "spec": pattern_spec
                }

        return {"pattern": "unknown", "score": 0, "spec": {}}


class PromptRefiner:
    """Core class that handles prompt analysis and refinement."""

    def __init__(self):
        self.quality_checker = QualityChecker()
        self.pattern_matcher = PatternMatcher()

    def extract_frontmatter(self, content: str) -> Tuple[Optional[str], str]:
        """Extract and return frontmatter and remaining content."""
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                return parts[1].strip(), parts[2].strip()
        return None, content

    def refine(self, content: str) -> Dict[str, any]:
        """Refine a prompt file and return analysis."""
        frontmatter, body = self.extract_frontmatter(content)

        issues = self.quality_checker.check(body)
        pattern = self.pattern_matcher.match(body)

        suggestions = self._generate_suggestions(body, pattern, issues)

        refined_body = self._apply_refinements(body, suggestions)

        result = {
            "original_length": len(body.split('\n')),
            "refined_length": len(refined_body.split('\n')),
            "issues_found": len(issues),
            "pattern_matched": pattern["pattern"],
            "suggestions": suggestions,
            "refined": refined_body
        }

        if frontmatter:
            result["frontmatter"] = frontmatter

        return result

    def _generate_suggestions(self, body: str, pattern: Dict, issues: List[Dict]) -> List[Dict[str, str]]:
        """Generate improvement suggestions."""
        suggestions = []
        body_lower = body.lower()

        for issue in issues:
            if issue["severity"] in ("error", "warning"):
                suggestions.append({
                    "type": issue["type"],
                    "priority": issue["severity"],
                    "message": issue["message"]
                })

        if '# ' not in body:
            suggestions.append({
                "type": "structure",
                "priority": "high",
                "message": "Add a title heading (# Title)"
            })

        if '## description' not in body_lower and 'description' not in body_lower:
            suggestions.append({
                "type": "structure",
                "priority": "medium",
                "message": "Add a Description section"
            })

        if '## requirements' not in body_lower and 'requirements' not in body_lower:
            suggestions.append({
                "type": "completeness",
                "priority": "medium",
                "message": "Add a Requirements section"
            })

        if '## goal' not in body_lower and 'goal' not in body_lower:
            suggestions.append({
                "type": "completeness",
                "priority": "medium",
                "message": "Add a Goal section"
            })

        if '## examples' not in body_lower and 'example' not in body_lower:
            suggestions.append({
                "type": "completeness",
                "priority": "low",
                "message": "Consider adding Examples section"
            })

        return suggestions

    def _apply_refinements(self, body: str, suggestions: List[Dict]) -> str:
        """Apply suggested refinements to the prompt."""
        refined = body

        if '# ' in body and '## description' not in body.lower():
            title_end = body.find('\n')
            if title_end == -1:
                title_end = len(body)
            refined = (body[:title_end] +
                      '\n\n## Description\n\n' +
                      body[title_end:].strip())

        if '## requirements' not in refined.lower() and 'requirements' not in refined.lower():
            refined += '\n\n## Requirements\n\n- Clear, actionable instructions\n- Specific output format expectations'

        if '## goal' not in refined.lower() and 'goal' not in refined.lower():
            refined += '\n\n## Goal\n\nDefine the primary objective of this prompt clearly.'

        return refined.strip()

    def analyze(self, content: str) -> Dict[str, any]:
        """Analyze prompt without modifying it."""
        frontmatter, body = self.extract_frontmatter(content)

        issues = self.quality_checker.check(body)
        pattern = self.pattern_matcher.match(body)

        return {
            "has_frontmatter": frontmatter is not None,
            "line_count": len(body.split('\n')),
            "issues": issues,
            "pattern": pattern["pattern"],
            "suggestions": self._generate_suggestions(body, pattern, issues)
        }


def format_human_readable(result: Dict, analyze_only: bool = False) -> str:
    """Format result as human-readable output."""
    output = []

    if analyze_only:
        output.append("=== PROMPT ANALYSIS ===\n")
        output.append(f"Pattern matched: {result.get('pattern', 'unknown')}")
        output.append(f"Line count: {result.get('line_count', 0)}")
        output.append(f"Has frontmatter: {'Yes' if result.get('has_frontmatter') else 'No'}")
    else:
        output.append("=== PROMPT REFINEMENT ===\n")
        output.append(f"Original lines: {result.get('original_length', 0)}")
        output.append(f"Refined lines: {result.get('refined_length', 0)}")
        output.append(f"Issues found: {result.get('issues_found', 0)}")
        output.append(f"Pattern matched: {result.get('pattern_matched', 'unknown')}")

    if result.get('issues'):
        output.append("\n--- Issues ---")
        for issue in result['issues']:
            output.append(f"[{issue['severity'].upper()}] {issue['message']}")

    if result.get('suggestions'):
        output.append("\n--- Suggestions ---")
        for suggestion in result['suggestions']:
            output.append(f"[{suggestion['priority'].upper()}] {suggestion['message']}")

    if not analyze_only and result.get('refined'):
        output.append("\n--- Refined Prompt ---")
        output.append(result['refined'])

    return '\n'.join(output)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Refine and improve prompt files using best practices",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.md --output refined.md
  %(prog)s input.md --check-only
  %(prog)s input.md --analyze --json
        """
    )

    parser.add_argument(
        "input",
        help="Input prompt file to refine"
    )

    parser.add_argument(
        "-o", "--output",
        help="Output file for refined prompt"
    )

    parser.add_argument(
        "-f", "--format",
        choices=["json", "text"],
        default="text",
        help="Output format (default: text)"
    )

    parser.add_argument(
        "-c", "--check-only",
        action="store_true",
        help="Check quality without modifying"
    )

    parser.add_argument(
        "-a", "--analyze",
        action="store_true",
        help="Analyze and provide suggestions only"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file '{args.input}' not found", file=sys.stderr)
        sys.exit(1)

    try:
        content = input_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f"Error reading input file: {e}", file=sys.stderr)
        sys.exit(1)

    refiner = PromptRefiner()

    try:
        if args.check_only or args.analyze:
            result = refiner.analyze(content)
        else:
            result = refiner.refine(content)
    except Exception as e:
        print(f"Error processing prompt: {e}", file=sys.stderr)
        if args.verbose:
            raise
        sys.exit(1)

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        analyze_only = args.check_only or args.analyze
        print(format_human_readable(result, analyze_only))

    if not args.check_only and not args.analyze and args.output:
        output_path = Path(args.output)
        refined_content = result.get('refined', content)
        if result.get('frontmatter'):
            refined_content = f"---\n{result['frontmatter']}\n---\n\n{refined_content}"
        try:
            output_path.write_text(refined_content, encoding='utf-8')
            if args.verbose:
                print(f"Refined prompt saved to: {args.output}", file=sys.stderr)
        except Exception as e:
            print(f"Error writing output file: {e}", file=sys.stderr)
            sys.exit(1)

    issues_count = len(result.get('issues', result.get('suggestions', [])))
    if issues_count > 3:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
