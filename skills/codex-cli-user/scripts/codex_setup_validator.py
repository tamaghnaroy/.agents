#!/usr/bin/env python3
"""
codex_setup_validator.py - Validates Codex CLI installation and configuration.

This script checks:
- Codex CLI installation and version
- API key configuration
- Node.js/npm environment
- Configuration files (config.toml, AGENTS.md)

Usage:
    python codex_setup_validator.py [--json] [--verbose]

Exit codes:
    0 - All checks passed
    1 - One or more checks failed
"""

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any


@dataclass
class CheckResult:
    """Structured result from a single validation check."""
    check: str
    passed: bool
    message: str
    details: dict = field(default_factory=dict)
    severity: str = "error"  # error, warning, info

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "check": self.check,
            "passed": self.passed,
            "message": self.message,
            "details": self.details,
            "severity": self.severity,
        }


def run_command(cmd: list[str], timeout: int = 10) -> tuple[int, str, str]:
    """Run a command and return exit code, stdout, stderr."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding='utf-8'
        )
        return result.returncode, result.stdout, result.stderr
    except FileNotFoundError:
        return -1, "", f"Command not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return -1, "", f"Command timed out after {timeout}s"
    except PermissionError:
        return -1, "", f"Permission denied running: {cmd[0]}"
    except Exception as e:
        return -1, "", str(e)


def check_codex_installation() -> CheckResult:
    """Check if Codex CLI is installed and get version."""
    # First check if codex is on PATH via shutil
    codex_path = shutil.which("codex")
    if codex_path is None:
        return CheckResult(
            check="codex_installation",
            passed=False,
            message="Codex CLI not found in PATH",
            details={
                "error": "'codex' executable not found",
                "hint": "Run: npm install -g @openai/codex",
                "alternative": "Use npx @openai/codex instead",
            },
        )

    returncode, stdout, stderr = run_command(["codex", "--version"])

    if returncode == 0:
        version = stdout.strip()
        return CheckResult(
            check="codex_installation",
            passed=True,
            message=f"Codex CLI installed: {version}",
            details={"version": version, "path": codex_path},
        )
    else:
        return CheckResult(
            check="codex_installation",
            passed=False,
            message="Codex CLI found but --version failed",
            details={"error": stderr.strip(), "path": codex_path},
        )


def check_api_key() -> CheckResult:
    """Check if OPENAI_API_KEY is configured and looks valid."""
    api_key = os.environ.get("OPENAI_API_KEY", "")

    if not api_key:
        return CheckResult(
            check="api_key",
            passed=False,
            message="OPENAI_API_KEY environment variable is not set",
            details={
                "configured": False,
                "hint": 'Run: export OPENAI_API_KEY="sk-..." or codex login',
            },
        )

    masked_key = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"

    # Basic format validation
    warnings = []
    if not api_key.startswith(("sk-", "sess-")):
        warnings.append("Key does not start with 'sk-' or 'sess-' — may be invalid")
    if len(api_key) < 20:
        warnings.append("Key seems unusually short")

    return CheckResult(
        check="api_key",
        passed=True,
        message=f"OPENAI_API_KEY is set ({masked_key})",
        details={
            "configured": True,
            "key_preview": masked_key,
            "warnings": warnings,
        },
        severity="warning" if warnings else "info",
    )


def check_node_npm() -> CheckResult:
    """Check Node.js and npm installation with version validation."""
    results: dict[str, Any] = {}
    warnings: list[str] = []

    # Check node
    returncode, stdout, stderr = run_command(["node", "--version"])
    if returncode == 0:
        node_version = stdout.strip()
        results["node"] = {"installed": True, "version": node_version}
        # Validate minimum Node.js version (18+)
        try:
            major = int(node_version.lstrip("v").split(".")[0])
            if major < 18:
                warnings.append(f"Node.js {node_version} detected; Codex CLI requires 18+")
        except (ValueError, IndexError):
            warnings.append(f"Could not parse Node.js version: {node_version}")
    else:
        results["node"] = {"installed": False, "error": stderr.strip()}

    # Check npm
    returncode, stdout, stderr = run_command(["npm", "--version"])
    if returncode == 0:
        results["npm"] = {"installed": True, "version": stdout.strip()}
    else:
        results["npm"] = {"installed": False, "error": stderr.strip()}

    passed = results["node"].get("installed", False) and results["npm"].get("installed", False)
    if warnings:
        results["warnings"] = warnings

    msg = "Node.js and npm are installed" if passed else "Node.js or npm missing"
    if warnings:
        msg += f" (with {len(warnings)} warning(s))"

    return CheckResult(
        check="node_npm",
        passed=passed,
        message=msg,
        details=results,
        severity="warning" if warnings else ("error" if not passed else "info"),
    )


def check_config() -> CheckResult:
    """Check for Codex configuration files and parse config.toml if present."""
    config_locations = {
        "config.toml": Path.home() / ".codex" / "config.toml",
        "AGENTS.md (project)": Path(".").resolve() / "AGENTS.md",
    }

    found: dict[str, Any] = {}
    for name, path in config_locations.items():
        entry: dict[str, Any] = {
            "path": str(path),
            "exists": path.exists(),
        }
        if path.exists():
            try:
                entry["size_bytes"] = path.stat().st_size
            except OSError:
                entry["size_bytes"] = None
        found[name] = entry

    # Try to parse config.toml for common keys
    config_toml_path = config_locations["config.toml"]
    parsed_settings: dict[str, Any] = {}
    if config_toml_path.exists():
        try:
            content = config_toml_path.read_text(encoding="utf-8")
            for line in content.splitlines():
                line = line.strip()
                if line and not line.startswith("#") and not line.startswith("[") and "=" in line:
                    key, _, value = line.partition("=")
                    parsed_settings[key.strip()] = value.strip().strip('"')
        except (OSError, UnicodeDecodeError) as e:
            parsed_settings["parse_error"] = str(e)

    if parsed_settings:
        found["parsed_settings"] = parsed_settings

    config_exists = found["config.toml"]["exists"]

    return CheckResult(
        check="config",
        passed=True,  # Config is optional
        message=f"Config: {'found' if config_exists else 'not found (using defaults)'}",
        details=found,
        severity="info",
    )


def check_git_repo() -> CheckResult:
    """Check if current directory is inside a git repository."""
    returncode, stdout, stderr = run_command(["git", "rev-parse", "--is-inside-work-tree"])

    if returncode == 0 and stdout.strip() == "true":
        # Get repo root
        _, root_out, _ = run_command(["git", "rev-parse", "--show-toplevel"])
        repo_root = root_out.strip()
        return CheckResult(
            check="git_repo",
            passed=True,
            message=f"Inside a git repository: {repo_root}",
            details={"repo_root": repo_root},
            severity="info",
        )
    else:
        return CheckResult(
            check="git_repo",
            passed=False,
            message="Not inside a git repository",
            details={
                "hint": "Codex CLI works best inside a git repo. Use --skip-git-repo-check to override.",
            },
            severity="warning",
        )


def check_shell_path() -> CheckResult:
    """Check that the npm global bin directory is on PATH."""
    returncode, stdout, stderr = run_command(["npm", "config", "get", "prefix"])

    if returncode != 0:
        return CheckResult(
            check="shell_path",
            passed=False,
            message="Could not determine npm prefix",
            details={"error": stderr.strip()},
            severity="warning",
        )

    npm_prefix = stdout.strip()
    # Global bin is prefix/bin on unix, prefix on windows
    if platform.system() == "Windows":
        global_bin = npm_prefix
    else:
        global_bin = str(Path(npm_prefix) / "bin")

    path_dirs = os.environ.get("PATH", "").split(os.pathsep)
    on_path = any(
        os.path.normcase(os.path.normpath(d)) == os.path.normcase(os.path.normpath(global_bin))
        for d in path_dirs
    )

    if on_path:
        return CheckResult(
            check="shell_path",
            passed=True,
            message=f"npm global bin ({global_bin}) is on PATH",
            details={"npm_prefix": npm_prefix, "global_bin": global_bin},
            severity="info",
        )
    else:
        return CheckResult(
            check="shell_path",
            passed=False,
            message=f"npm global bin ({global_bin}) is NOT on PATH",
            details={
                "npm_prefix": npm_prefix,
                "global_bin": global_bin,
                "hint": f"Add {global_bin} to your PATH",
            },
            severity="warning",
        )


def get_environment_summary() -> dict[str, Any]:
    """Collect a summary of the runtime environment."""
    return {
        "platform": platform.system(),
        "platform_version": platform.version(),
        "python_version": platform.python_version(),
        "cwd": str(Path.cwd()),
        "home": str(Path.home()),
        "shell": os.environ.get("SHELL", os.environ.get("COMSPEC", "unknown")),
    }


def check_codex_help() -> CheckResult:
    """Check if codex --help works and contains expected content."""
    returncode, stdout, stderr = run_command(["codex", "--help"])

    if returncode == 0:
        # Verify help output contains expected keywords
        help_text = stdout.lower()
        expected_keywords = ["exec", "model", "sandbox"]
        found_keywords = [kw for kw in expected_keywords if kw in help_text]
        missing_keywords = [kw for kw in expected_keywords if kw not in help_text]

        return CheckResult(
            check="codex_help",
            passed=True,
            message="Codex CLI help is accessible",
            details={
                "help_output_length": len(stdout),
                "found_keywords": found_keywords,
                "missing_keywords": missing_keywords,
            },
        )
    else:
        return CheckResult(
            check="codex_help",
            passed=False,
            message="Failed to get Codex CLI help",
            details={"error": stderr.strip()},
        )


def validate_setup(json_output: bool = False, verbose: bool = False) -> int:
    """Run all validation checks and report results."""
    check_results: list[CheckResult] = [
        check_node_npm(),
        check_shell_path(),
        check_codex_installation(),
        check_codex_help(),
        check_api_key(),
        check_config(),
        check_git_repo(),
    ]

    passed = sum(1 for c in check_results if c.passed)
    failed = sum(1 for c in check_results if not c.passed and c.severity == "error")
    warnings = sum(1 for c in check_results if not c.passed and c.severity == "warning")
    total = len(check_results)

    env_summary = get_environment_summary()

    if json_output:
        result = {
            "status": "ready" if failed == 0 else "incomplete",
            "summary": {
                "total": total,
                "passed": passed,
                "failed": failed,
                "warnings": warnings,
            },
            "environment": env_summary,
            "checks": {c.check: c.to_dict() for c in check_results},
        }
        print(json.dumps(result, indent=2))
    else:
        print("=" * 60)
        print("CODEX CLI SETUP VALIDATOR")
        print("=" * 60)
        print()

        if verbose:
            print("ENVIRONMENT")
            print("-" * 40)
            for key, value in env_summary.items():
                print(f"  {key}: {value}")
            print()

        for check in check_results:
            if check.passed:
                status = "PASS"
                icon = "+"
            elif check.severity == "warning":
                status = "WARN"
                icon = "!"
            else:
                status = "FAIL"
                icon = "X"

            print(f"[{icon}] {check.check}: {status}")
            print(f"    {check.message}")

            if verbose and check.details:
                for key, value in check.details.items():
                    if isinstance(value, (dict, list)):
                        print(f"    {key}: {json.dumps(value)}")
                    else:
                        print(f"    {key}: {value}")
            print()

        print("=" * 60)
        print(f"SUMMARY: {passed}/{total} checks passed", end="")
        if warnings:
            print(f", {warnings} warning(s)", end="")
        print()

        if failed == 0 and warnings == 0:
            print("Status: Codex CLI is ready to use!")
        elif failed == 0:
            print("Status: Codex CLI is usable, but review warnings above.")
        else:
            print("Status: Setup incomplete. See failures above.")
        print("=" * 60)

    return 0 if failed == 0 else 1


def main():
    parser = argparse.ArgumentParser(
        description="Validate Codex CLI installation and configuration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python codex_setup_validator.py
    python codex_setup_validator.py --json
    python codex_setup_validator.py --verbose
        """
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results in JSON format"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show detailed check information"
    )
    
    args = parser.parse_args()
    
    exit_code = validate_setup(json_output=args.json, verbose=args.verbose)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
