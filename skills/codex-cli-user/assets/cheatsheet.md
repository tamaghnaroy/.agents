# Codex CLI Workflow Cheatsheet

Common commands for daily Codex CLI usage.

## Installation & Auth

```bash
# Install
npm install -g @openai/codex

# Authenticate
codex login

# Or set API key (Linux/macOS)
export OPENAI_API_KEY="sk-..."

# Or set API key (Windows PowerShell)
$env:OPENAI_API_KEY="sk-..."
```

## Interactive Mode

```bash
# Start interactive TUI
codex

# Start with a prompt
codex "review this project"

# With full access
codex --full-auto

# Attach an image
codex -i screenshot.png "fix this UI layout"

# Enable web search
codex --search "find latest React patterns"
```

## Non-Interactive (codex exec)

```bash
# Read-only analysis (default sandbox)
codex exec "explain the purpose of this codebase"

# Full-auto: can edit files and run commands
codex exec --full-auto "fix all typos in comments"

# Full-auto + workspace write access
codex exec --full-auto -s workspace-write "set up test infrastructure"

# Specify model
codex exec -m o4-mini "analyze this codebase"

# Change working directory
codex exec -C /path/to/project "review the code"

# Add extra directory to context
codex exec --add-dir ../shared-lib "check shared utilities"

# JSON output for piping
codex exec --json "summarize the repo" | jq

# Save final message to file
codex exec -o result.md "generate release notes"

# Ephemeral (don't persist session)
codex exec --ephemeral "quick analysis"
```

## Common Workflows

### Refactoring
```bash
codex exec --full-auto \
  "refactor src/module.js to use dependency injection and update tests"
```

### Code Review
```bash
codex exec -o review.md \
  "review src/feature.js for security issues and best practices"
```

### Debugging
```bash
codex exec "analyze error.log and src/broken.py, suggest a fix"
```

### Test Generation
```bash
codex exec --full-auto \
  "add comprehensive unit tests for src/utils.js"
```

### Documentation
```bash
codex exec --full-auto \
  "add JSDoc comments to all exported functions in src/api.js"
```

## Configuration

```bash
# User config
cat ~/.codex/config.toml

# Project instructions (auto-read by Codex)
cat AGENTS.md

# Override config per invocation
codex exec -c model="gpt-4o" "task"

# Use named profile
codex exec -p my-profile "task"
```

## Safety Best Practices

1. **Start with read-only** - Default `codex exec` is safest
2. **Commit before major operations**
3. **Use `--full-auto` deliberately** - Only when edits are needed
4. **Prefer `workspace-write`** over `danger-full-access`
5. **Use version control** always

## Troubleshooting

```bash
# Verify authentication
codex login

# Get help
codex --help

# Test basic functionality
codex exec "list files in current directory"

# Validate setup (using skill script)
python codex_setup_validator.py
```

## Quick Flags Reference

| Flag | Short | Description |
|------|-------|-------------|
| `--full-auto` | | Enable full autonomous mode |
| `--sandbox` | `-s` | Set sandbox (read-only/workspace-write/danger-full-access) |
| `--model` | `-m` | Specify model |
| `--add-dir` | | Add extra directory to context |
| `--cd` | `-C` | Change working directory |
| `--config` | `-c` | Override config key=value |
| `--profile` | `-p` | Use named config profile |
| `--image` | `-i` | Attach image to prompt |
| `--json` | | JSON Lines output (exec only) |
| `--output-last-message` | `-o` | Save final message to file (exec only) |
| `--ephemeral` | | Don't persist session (exec only) |
| `--search` | | Enable live web search |
| `--yolo` | | Bypass all safety (DANGEROUS) |
| `--help` | | Show help |
