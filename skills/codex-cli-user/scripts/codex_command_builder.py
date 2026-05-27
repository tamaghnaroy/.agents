#!/usr/bin/env python3
"""
codex_command_builder.py - Interactive helper for building Codex CLI commands.

This script helps users construct Codex CLI commands with proper flags,
approval modes, file context, and best practices.

Usage:
    python codex_command_builder.py [--json] [--output-cmd]

Exit codes:
    0 - Success
    1 - Error
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


PERMISSION_LEVELS = {
    "read-only": {
        "description": "Default for codex exec. Can only read files (safest)",
        "use_for": "Analysis, code review, investigation",
        "risk": "Low",
        "flags": [],
    },
    "full-auto": {
        "description": "Can edit files and run commands in working directory",
        "use_for": "Trusted refactoring, applying fixes, CI/CD",
        "risk": "Medium",
        "flags": ["--full-auto"],
    },
    "full-auto-workspace-write": {
        "description": "Full-auto with broader write access to workspace",
        "use_for": "Project scaffolding, multi-file changes",
        "risk": "High",
        "flags": ["--full-auto", "--sandbox", "workspace-write"],
    },
    "yolo": {
        "description": "Bypass ALL safety checks (DANGEROUS)",
        "use_for": "Isolated containers/VMs only",
        "risk": "Critical",
        "flags": ["--dangerously-bypass-approvals-and-sandbox"],
    },
}


def prompt_choice(message: str, choices: list[str], default: str | None = None) -> str:
    """Prompt user to select from choices."""
    if not sys.stdin.isatty():
        return default or choices[0]
    
    print(f"\n{message}")
    for i, choice in enumerate(choices, 1):
        marker = " (default)" if choice == default else ""
        print(f"  {i}. {choice}{marker}")
    
    while True:
        try:
            response = input("Enter number: ").strip()
            if not response and default:
                return default
            idx = int(response) - 1
            if 0 <= idx < len(choices):
                return choices[idx]
            print("Invalid selection. Please try again.")
        except ValueError:
            print("Please enter a number.")


def prompt_input(message: str, default: str | None = None, required: bool = False) -> str:
    """Prompt user for input."""
    if not sys.stdin.isatty():
        return default or ""
    
    default_str = f" [{default}]" if default else ""
    prompt = f"{message}{default_str}: "
    
    while True:
        response = input(prompt).strip()
        if response:
            return response
        if default is not None:
            return default
        if not required:
            return ""
        print("This field is required.")


def prompt_yes_no(message: str, default: bool = False) -> bool:
    """Prompt user for yes/no."""
    if not sys.stdin.isatty():
        return default
    
    suffix = " [Y/n]: " if default else " [y/N]: "
    response = input(f"{message}{suffix}").strip().lower()
    
    if not response:
        return default
    return response in ("y", "yes")


def explain_permission_levels() -> None:
    """Print explanation of permission levels."""
    print("\n" + "=" * 60)
    print("PERMISSION LEVELS (for codex exec)")
    print("=" * 60)
    
    for level, info in PERMISSION_LEVELS.items():
        print(f"\n{level.upper()}")
        print(f"  Description: {info['description']}")
        print(f"  Best for: {info['use_for']}")
        print(f"  Risk level: {info['risk']}")
        flags_str = " ".join(info['flags']) if info['flags'] else "(none, default)"
        print(f"  CLI flags: {flags_str}")
    
    print("\n" + "=" * 60)


def build_command_interactive() -> dict[str, Any]:
    """Interactively build a Codex CLI command."""
    print("=" * 60)
    print("CODEX CLI COMMAND BUILDER")
    print("=" * 60)
    
    config = {}
    
    # Task description
    print("\n1. TASK DESCRIPTION")
    print("-" * 40)
    config["task"] = prompt_input(
        "What do you want Codex to do?",
        required=True
    )
    
    # Permission level
    print("\n2. PERMISSION LEVEL")
    print("-" * 40)
    if prompt_yes_no("Would you like to see permission level explanations?"):
        explain_permission_levels()
    
    config["permission"] = prompt_choice(
        "Select permission level:",
        ["read-only", "full-auto", "full-auto-workspace-write", "yolo"],
        default="read-only"
    )
    
    # Working directory
    print("\n3. WORKING DIRECTORY (optional)")
    print("-" * 40)
    if prompt_yes_no("Change working directory?"):
        cwd = prompt_input("Enter directory path:")
        if cwd:
            path = Path(cwd)
            if path.exists() and path.is_dir():
                config["cd"] = str(path)
                print(f"  Working dir: {path}")
            else:
                print(f"  Warning: Directory not found - {path}")
                if prompt_yes_no("Add anyway?"):
                    config["cd"] = str(path)
    
    # Additional directories
    print("\n4. ADDITIONAL CONTEXT DIRS (optional)")
    print("-" * 40)
    add_dirs = []
    if prompt_yes_no("Add extra directories to context?"):
        while True:
            dir_path = prompt_input("Enter directory path (or press Enter to finish)")
            if not dir_path:
                break
            add_dirs.append(dir_path)
            print(f"  Added: {dir_path}")
    config["add_dirs"] = add_dirs
    
    # Model
    print("\n5. MODEL (optional)")
    print("-" * 40)
    if prompt_yes_no("Specify a model?"):
        config["model"] = prompt_choice(
            "Select model:",
            ["o4-mini", "o3", "gpt-4o", "gpt-4o-mini"],
            default="o4-mini"
        )
    
    # Output options
    print("\n6. OUTPUT OPTIONS (optional)")
    print("-" * 40)
    if prompt_yes_no("Save output to file?"):
        config["output_file"] = prompt_input("Output file path:", default="result.md")
    if prompt_yes_no("Use JSON output?"):
        config["json_output"] = True
    if prompt_yes_no("Ephemeral session (don't persist)?"):
        config["ephemeral"] = True
    
    return config


def construct_command(config: dict[str, Any]) -> str:
    """Construct the Codex CLI command from config."""
    parts = ["codex", "exec"]
    
    # Add permission flags
    permission = config.get("permission", "read-only")
    if permission in PERMISSION_LEVELS:
        parts.extend(PERMISSION_LEVELS[permission]["flags"])
    
    # Add model
    if config.get("model"):
        parts.extend(["-m", config["model"]])
    
    # Add working directory
    if config.get("cd"):
        parts.extend(["-C", config["cd"]])
    
    # Add extra directories
    for d in config.get("add_dirs", []):
        parts.extend(["--add-dir", d])
    
    # Add output options
    if config.get("output_file"):
        parts.extend(["-o", config["output_file"]])
    if config.get("json_output"):
        parts.append("--json")
    if config.get("ephemeral"):
        parts.append("--ephemeral")
    
    # Add task (quoted)
    task = config.get("task", "")
    if " " in task or '"' in task or "'" in task:
        task_escaped = task.replace('"', '\\"')
        parts.append(f'"{ task_escaped}"')
    else:
        parts.append(task)
    
    return " ".join(parts)


def print_recommendations(config: dict[str, Any]) -> None:
    """Print safety and usage recommendations."""
    print("\n" + "=" * 60)
    print("RECOMMENDATIONS")
    print("=" * 60)
    
    permission = config.get("permission", "read-only")
    
    if permission == "yolo":
        print("\n[!] DANGER: You selected YOLO mode.")
        print("   - ALL safety checks are bypassed")
        print("   - Only use inside isolated containers/VMs")
        print("   - Ensure you have version control (git) in place")
    elif permission == "full-auto-workspace-write":
        print("\n[!] WARNING: Full-auto with workspace-write selected.")
        print("   - Codex can edit files and run commands broadly")
        print("   - Use in trusted environments only")
        print("   - Ensure you have version control (git) in place")
    elif permission == "full-auto":
        print("\n[i] NOTE: Full-auto mode selected.")
        print("   - Codex can edit files and run commands in working dir")
        print("   - Review changes after completion")
        print("   - Consider committing before running")
    else:
        print("\n[OK] Good choice with read-only mode for safety.")
        print("   - Codex will analyze but not modify anything")
        print("   - Use --full-auto when you need edits applied")
    
    if not config.get("cd") and not config.get("add_dirs"):
        print("\n[i] Using current directory as context.")
        print("   - Codex reads the git repo automatically")
        print("   - Use -C to change directory or --add-dir for extra dirs")
        print("   - Reference specific files in your task description")


def build_command(json_output: bool = False, output_cmd: bool = False, interactive: bool = True) -> int:
    """Main command building logic."""
    try:
        if interactive and sys.stdin.isatty():
            config = build_command_interactive()
        else:
            # Non-interactive defaults
            config = {
                "task": "your task here",
                "permission": "read-only",
                "add_dirs": [],
            }
        
        command = construct_command(config)
        
        if json_output:
            result = {
                "config": config,
                "command": command,
                "safety_warnings": config.get("permission") in ("full-auto", "full-auto-workspace-write", "yolo"),
            }
            print(json.dumps(result, indent=2))
        elif output_cmd:
            print(command)
        else:
            print("\n" + "=" * 60)
            print("GENERATED COMMAND")
            print("=" * 60)
            print(f"\n{command}\n")
            
            print_recommendations(config)
            
            print("\n" + "=" * 60)
            print("USAGE")
            print("=" * 60)
            print("\nCopy the command above and run it in your terminal.")
            print("Or use --output-cmd flag to get just the command:")
            print(f"  python {sys.argv[0]} --output-cmd")
        
        return 0
    except KeyboardInterrupt:
        print("\n\nCancelled by user.")
        return 1
    except Exception as e:
        if json_output:
            print(json.dumps({"error": str(e)}))
        else:
            print(f"Error: {e}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description="Interactive helper for building Codex CLI commands",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python codex_command_builder.py              # Interactive mode
    python codex_command_builder.py --json       # JSON output
    python codex_command_builder.py --output-cmd # Command only
    python codex_command_builder.py --explain    # Show approval mode help
        """
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results in JSON format"
    )
    parser.add_argument(
        "--output-cmd",
        action="store_true",
        help="Output only the generated command"
    )
    parser.add_argument(
        "--explain",
        action="store_true",
        help="Show permission level explanations and exit"
    )
    parser.add_argument(
        "--no-interactive",
        action="store_true",
        help="Skip interactive prompts (use defaults)"
    )
    
    args = parser.parse_args()
    
    if args.explain:
        explain_permission_levels()
        return 0
    
    exit_code = build_command(
        json_output=args.json,
        output_cmd=args.output_cmd,
        interactive=not args.no_interactive
    )
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
