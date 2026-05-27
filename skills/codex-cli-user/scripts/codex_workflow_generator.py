#!/usr/bin/env python3
"""
codex_workflow_generator.py - Generates common Codex CLI workflow commands.

This script provides pre-built workflow templates for common development
tasks like refactoring, testing, debugging, and code review.

Usage:
    python codex_workflow_generator.py <workflow> [--target TARGET] [--json]

Workflows:
    refactor    - Code refactoring workflow
    test        - Test generation workflow
    debug       - Debugging workflow
    review      - Code review workflow
    docs        - Documentation generation workflow
    scaffold    - Project scaffolding workflow

Exit codes:
    0 - Success
    1 - Error or unknown workflow
"""

import argparse
import json
import sys
import textwrap
from dataclasses import dataclass, field
from typing import Any


@dataclass
class WorkflowStep:
    """A single step in a multi-step workflow."""
    description: str
    command: str
    needs_write: bool = False
    optional: bool = False


WORKFLOWS: dict[str, dict[str, Any]] = {
    "refactor": {
        "name": "Code Refactoring",
        "description": "Safely refactor code with full-auto mode",
        "needs_write": True,
        "prompt_template": "Refactor {target} to improve code quality. Follow existing patterns, add comments where needed, and ensure the code remains functional.",
        "context_hint": "Reference target file paths in the prompt",
        "prerequisites": [
            "Ensure all changes are committed to version control",
            "Identify test files related to the target",
        ],
        "post_steps": [
            "Review the generated diff for correctness",
            "Run the test suite to verify no regressions",
        ],
        "tips": [
            "Mention related test files in your prompt",
            "Commit before running to enable easy rollback",
            "Run tests after refactoring",
        ],
    },
    "test": {
        "name": "Test Generation",
        "description": "Generate comprehensive unit tests with full-auto",
        "needs_write": True,
        "prompt_template": "Generate comprehensive unit tests for {target}. Cover edge cases, error conditions, and happy paths. Use the existing test framework and patterns.",
        "context_hint": "Reference source files and existing test files in the prompt",
        "prerequisites": [
            "Know the testing framework used in the project",
            "Identify source files that need test coverage",
        ],
        "post_steps": [
            "Run the generated tests to verify they pass",
            "Check code coverage to identify gaps",
        ],
        "tips": [
            "Specify the testing framework in your prompt",
            "Mention existing test patterns to follow",
            "Review generated tests for completeness",
        ],
    },
    "debug": {
        "name": "Debugging",
        "description": "Analyze errors and identify root causes (read-only)",
        "needs_write": False,
        "prompt_template": "Analyze the error in {target} and identify the root cause. Explain what's happening and provide a fix.",
        "context_hint": "Mention error log files and source files in the prompt",
        "prerequisites": [
            "Collect error messages, logs, or stack traces",
            "Identify the files involved in the error",
        ],
        "post_steps": [
            "Apply the suggested fix using --full-auto if appropriate",
            "Verify the fix resolves the original error",
        ],
        "tips": [
            "Include error messages or log file paths in your prompt",
            "Mention stack traces if available",
            "Uses read-only mode for safe investigation",
        ],
    },
    "review": {
        "name": "Code Review",
        "description": "Review code for issues (read-only, output to file)",
        "needs_write": False,
        "prompt_template": "Review {target} for security issues, performance problems, and best practice violations. Provide specific recommendations.",
        "context_hint": "Reference the files to review in the prompt",
        "prerequisites": [
            "Identify the files or modules to review",
        ],
        "post_steps": [
            "Read the review output and prioritize findings",
            "Create issues or tasks for each finding",
        ],
        "tips": [
            "Uses read-only mode (safe for analysis)",
            "Use -o to save review to a file",
            "Focus on one concern at a time",
        ],
    },
    "docs": {
        "name": "Documentation",
        "description": "Generate or improve documentation with full-auto",
        "needs_write": True,
        "prompt_template": "Generate documentation for {target}. Include function descriptions, parameter explanations, and usage examples.",
        "context_hint": "Reference source files to document in the prompt",
        "prerequisites": [
            "Decide on documentation format (JSDoc, docstrings, Markdown, etc.)",
        ],
        "post_steps": [
            "Review generated documentation for accuracy",
            "Verify code examples compile/run correctly",
        ],
        "tips": [
            "Specify documentation format (JSDoc, docstrings, etc.)",
            "Include examples in documentation",
            "Review generated docs for accuracy",
        ],
    },
    "scaffold": {
        "name": "Project Scaffolding",
        "description": "Generate project structure with full-auto + workspace-write",
        "needs_write": True,
        "extra_flags": ["--sandbox", "workspace-write"],
        "prompt_template": "Create a new {target} project structure with best practices. Include configuration files, directory structure, and starter files.",
        "context_hint": "Mention existing project files if extending",
        "prerequisites": [
            "Choose a target directory for the new project",
            "Decide on framework, language, and tooling",
        ],
        "post_steps": [
            "Verify the generated directory structure",
            "Install dependencies and run initial build",
        ],
        "tips": [
            "Specify framework and language",
            "Include configuration requirements",
            "Uses workspace-write for broader file creation",
        ],
    },
}


def validate_workflow_name(name: str) -> tuple[bool, str]:
    """Validate that a workflow name is known. Returns (valid, error_message)."""
    if not name:
        return False, "Workflow name cannot be empty"
    if name in WORKFLOWS:
        return True, ""
    # Check for close matches
    close = [w for w in WORKFLOWS if w.startswith(name[:3])]
    if close:
        return False, f"Unknown workflow '{name}'. Did you mean: {', '.join(close)}?"
    return False, f"Unknown workflow '{name}'. Available: {', '.join(WORKFLOWS.keys())}"


def format_step_list(label: str, items: list[str], indent: int = 2) -> str:
    """Format a numbered list of steps with a label."""
    lines = [f"{label}"]
    prefix = " " * indent
    for i, item in enumerate(items, 1):
        lines.append(f"{prefix}{i}. {item}")
    return "\n".join(lines)


def list_workflows(json_output: bool = False) -> None:
    """Print available workflows."""
    if json_output:
        summary = {}
        for key, workflow in WORKFLOWS.items():
            summary[key] = {
                "name": workflow["name"],
                "description": workflow["description"],
                "needs_write": workflow.get("needs_write", False),
                "has_prerequisites": bool(workflow.get("prerequisites")),
                "has_post_steps": bool(workflow.get("post_steps")),
            }
        print(json.dumps({"workflows": summary}, indent=2))
        return

    print("=" * 60)
    print("AVAILABLE WORKFLOWS")
    print("=" * 60)
    print()

    for key, workflow in WORKFLOWS.items():
        write_mode = "full-auto" if workflow.get("needs_write") else "read-only"
        print(f"{key}")
        print(f"  Name: {workflow['name']}")
        print(f"  Description: {workflow['description']}")
        print(f"  Default mode: {write_mode}")
        if workflow.get("extra_flags"):
            print(f"  Extra flags: {' '.join(workflow['extra_flags'])}")
        print()


def build_command_parts(
    workflow: dict[str, Any],
    target: str,
    full_auto: bool = False,
    model: str | None = None,
    output_file: str | None = None,
) -> list[str]:
    """Build the command parts list from workflow config and overrides."""
    use_full_auto = full_auto or workflow.get("needs_write", False)

    parts = ["codex", "exec"]
    if use_full_auto:
        parts.append("--full-auto")

    for flag in workflow.get("extra_flags", []):
        parts.append(flag)

    if model:
        parts.extend(["-m", model])

    if output_file:
        parts.extend(["-o", output_file])

    prompt = workflow["prompt_template"].format(target=target)
    parts.append(f'"{prompt}"')

    return parts


def generate_workflow(
    workflow_name: str,
    target: str,
    full_auto: bool = False,
    json_output: bool = False,
    verbose: bool = False,
    model: str | None = None,
    output_file: str | None = None,
) -> int:
    """Generate a workflow command with optional verbose step-by-step output."""
    valid, error_msg = validate_workflow_name(workflow_name)
    if not valid:
        if json_output:
            print(json.dumps({"error": error_msg}))
        else:
            print(f"Error: {error_msg}")
        return 1

    workflow = WORKFLOWS[workflow_name]
    use_full_auto = full_auto or workflow.get("needs_write", False)

    parts = build_command_parts(workflow, target, full_auto, model, output_file)
    command = " ".join(parts)

    if json_output:
        result: dict[str, Any] = {
            "workflow": workflow_name,
            "workflow_info": {
                "name": workflow["name"],
                "description": workflow["description"],
                "needs_write": workflow.get("needs_write", False),
                "tips": workflow["tips"],
                "context_hint": workflow["context_hint"],
                "prerequisites": workflow.get("prerequisites", []),
                "post_steps": workflow.get("post_steps", []),
            },
            "command": command,
            "full_auto": use_full_auto,
            "target": target,
        }
        if model:
            result["model"] = model
        if output_file:
            result["output_file"] = output_file
        print(json.dumps(result, indent=2))
    else:
        write_mode = "full-auto" if use_full_auto else "read-only"
        print("=" * 60)
        print(f"WORKFLOW: {workflow['name']}")
        print("=" * 60)
        print()
        print(f"Description: {workflow['description']}")
        print(f"Default mode: {write_mode}")
        print(f"Target: {target}")
        print()

        # Show prerequisites if verbose
        prereqs = workflow.get("prerequisites", [])
        if prereqs and verbose:
            print(format_step_list("PREREQUISITES:", prereqs))
            print()

        print("-" * 60)
        print("COMMAND")
        print("-" * 60)
        print(f"\n  {command}\n")

        # Show post-steps if verbose
        post_steps = workflow.get("post_steps", [])
        if post_steps and verbose:
            print(format_step_list("AFTER RUNNING:", post_steps))
            print()

        print("-" * 60)
        print("TIPS")
        print("-" * 60)
        for tip in workflow["tips"]:
            print(f"  - {tip}")
        print()
        print(f"Context hint: {workflow['context_hint']}")
        print()

        if use_full_auto:
            print("[!] This workflow uses --full-auto mode.")
            print("    Ensure you have version control and review changes after.")

    return 0


def generate_all_workflows(target: str = "your-target", model: str | None = None) -> dict[str, Any]:
    """Generate all workflow commands for reference."""
    results: dict[str, Any] = {}

    for name, workflow in WORKFLOWS.items():
        parts = build_command_parts(workflow, target, model=model)
        results[name] = {
            "command": " ".join(parts),
            "full_auto": workflow.get("needs_write", False),
            "description": workflow["description"],
            "prerequisites": workflow.get("prerequisites", []),
            "post_steps": workflow.get("post_steps", []),
        }

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Generate common Codex CLI workflow commands",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
        Examples:
            python codex_workflow_generator.py list
            python codex_workflow_generator.py list --json
            python codex_workflow_generator.py refactor --target "auth module"
            python codex_workflow_generator.py refactor --target "auth module" --verbose
            python codex_workflow_generator.py test --target src/utils.py -m o4-mini
            python codex_workflow_generator.py debug --target "database connection"
            python codex_workflow_generator.py review --target src/api.js -o review.md
            python codex_workflow_generator.py all --json
        """)
    )
    parser.add_argument(
        "workflow",
        help="Workflow name (refactor, test, debug, review, docs, scaffold) or 'list' or 'all'"
    )
    parser.add_argument(
        "--target",
        default="your-target",
        help="Target for the workflow (file, module, etc.)"
    )
    parser.add_argument(
        "--full-auto",
        action="store_true",
        help="Force full-auto mode (override workflow default)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output in JSON format"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show prerequisites and post-steps"
    )
    parser.add_argument(
        "--model", "-m",
        default=None,
        help="Specify model override (e.g., o4-mini, gpt-4o)"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Save Codex output to a file (adds -o flag to command)"
    )

    args = parser.parse_args()

    if args.workflow == "list":
        list_workflows(json_output=args.json)
        return 0

    if args.workflow == "all":
        workflows = generate_all_workflows(args.target, model=args.model)
        if args.json:
            print(json.dumps(workflows, indent=2))
        else:
            print("=" * 60)
            print("ALL WORKFLOW COMMANDS")
            print("=" * 60)
            print()
            for name, info in workflows.items():
                print(f"{name}: {info['description']}")
                print(f"  Command: {info['command']}")
                if args.verbose and info.get("prerequisites"):
                    for pre in info["prerequisites"]:
                        print(f"  Pre: {pre}")
                print()
        return 0

    exit_code = generate_workflow(
        args.workflow,
        args.target,
        args.full_auto,
        args.json,
        verbose=args.verbose,
        model=args.model,
        output_file=args.output,
    )
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
