# Codex CLI Quick Start Guide

Get up and running with OpenAI Codex CLI in 5 minutes.

## Prerequisites

- Node.js 18+ and npm
- OpenAI account (ChatGPT or API key)

## Step 1: Install Codex CLI

```bash
npm install -g @openai/codex
```

## Step 2: Authenticate

```bash
# Interactive login (recommended)
codex login

# Or use an API key directly
export OPENAI_API_KEY="sk-your-key-here"
```

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

## Step 3: Start Interactive Session

```bash
codex
```

This launches the interactive terminal UI (TUI). Type your task and Codex will work on it.

## Step 4: Try Non-Interactive Mode

```bash
codex exec "list all JavaScript files in this directory"
```

`codex exec` runs non-interactively. By default it uses a read-only sandbox (safe for analysis).

## Step 5: Make Changes with Full-Auto

```bash
# Full-auto lets Codex edit files and run commands
codex exec --full-auto "add JSDoc comments to test.js"
```

## Common First Tasks

### Explain Code
```bash
codex exec "explain the main function in src/app.js"
```

### Refactor
```bash
codex exec --full-auto "convert old.js to use async/await"
```

### Generate Tests
```bash
codex exec --full-auto "generate unit tests for src/utils.js"
```

### Code Review
```bash
codex exec -o review.md "review src/new-feature.js for potential bugs"
```

## Understanding Permissions

### Default (Read-Only)
```bash
codex exec "analyze this codebase"
# Codex can read files but won't change anything
```

### Full-Auto Mode
```bash
codex exec --full-auto "fix all typos in comments"
# Codex can edit files and run commands in the working directory
```

### Full-Auto + Workspace Write
```bash
codex exec --full-auto --sandbox workspace-write "set up test infrastructure"
# Broader write access within the workspace
```

**Recommendation**: Start with default read-only for analysis, use `--full-auto` when you need edits.

## Next Steps

1. **Explore the help**: `codex --help`
2. **Try different tasks**: Start small and build confidence
3. **Create AGENTS.md**: Add project instructions Codex reads automatically
4. **Configure defaults**: Edit `~/.codex/config.toml`
5. **Read the full guide**: See SKILL.md for comprehensive documentation

## Quick Reference Card

```bash
# Interactive
codex                                         # Start TUI session
codex "start with a prompt"                   # TUI with initial prompt

# Non-interactive (codex exec)
codex exec "task description"                 # Read-only (default)
codex exec --full-auto "task"                 # Can edit & run commands
codex exec --full-auto -s workspace-write "t" # Broader write access
codex exec --json "task" | jq                 # Machine-readable output
codex exec -o result.md "task"                # Save final message
codex exec -m o4-mini "task"                  # Specify model
codex exec -C /path "task"                    # Change working dir

# Auth & help
codex login                                   # Authenticate
codex --help                                  # Show help
```

## Getting Help

If you encounter issues:

1. Verify authentication: `codex login`
2. Check help: `codex --help`
3. Try a simple read-only task first
4. Check the troubleshooting section in SKILL.md
