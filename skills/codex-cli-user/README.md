# Codex CLI User Skill

Expert guidance for using OpenAI Codex CLI: installation, configuration, command patterns, permissions, and productivity workflows.

## Overview

This skill provides comprehensive guidance for daily usage of the OpenAI Codex CLI tool. It covers:

- **Installation & Authentication** - Setup via npm, `codex login`, or API key
- **Interactive Mode** - Terminal UI (TUI) for conversational coding
- **Non-Interactive Mode** - `codex exec` for scripted/CI workflows
- **Permission Levels** - Read-only, full-auto, workspace-write, sandbox control
- **Configuration** - `~/.codex/config.toml` and `AGENTS.md` project instructions
- **Workflow Patterns** - Refactoring, testing, debugging, code review, documentation

## Contents

```
codex-cli-user/
  SKILL.md                              # Main skill documentation
  README.md                             # This file
  scripts/
    codex_command_builder.py             # Interactive command builder
    codex_workflow_generator.py          # Workflow template generator
    codex_setup_validator.py             # Installation validator
  references/
    command-reference.md                 # Complete CLI reference
    quickstart-guide.md                  # 5-minute getting started guide
  assets/
    cheatsheet.md                        # Daily-use cheatsheet
  expected_outputs/
    (sample outputs for validation)
```

## Quick Start

```bash
# Install Codex CLI
npm install -g @openai/codex

# Authenticate
codex login

# Interactive session
codex

# Non-interactive (read-only by default)
codex exec "explain this codebase"

# Non-interactive with edit permissions
codex exec --full-auto "fix all typos in comments"
```

## Scripts Usage

### Command Builder
```bash
python scripts/codex_command_builder.py              # Interactive
python scripts/codex_command_builder.py --json        # JSON output
python scripts/codex_command_builder.py --explain      # Show permission levels
```

### Workflow Generator
```bash
python scripts/codex_workflow_generator.py list                          # List workflows
python scripts/codex_workflow_generator.py refactor --target "auth module"  # Generate command
python scripts/codex_workflow_generator.py all --json                     # All workflows as JSON
```

### Setup Validator
```bash
python scripts/codex_setup_validator.py              # Check installation
python scripts/codex_setup_validator.py --json        # JSON output
python scripts/codex_setup_validator.py --verbose     # Detailed output
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| `codex` | Interactive TUI session |
| `codex exec` | Non-interactive mode (read-only default) |
| `--full-auto` | Allow file edits and command execution |
| `--sandbox` | Control sandbox level (read-only/workspace-write/danger-full-access) |
| `AGENTS.md` | Project-level instructions (auto-read by Codex) |
| `~/.codex/config.toml` | User-global configuration |

## Dependencies

- Python Standard Library only (no external packages)
- Node.js 18+ and npm (for Codex CLI itself)

## License

MIT + Commons Clause
