# Codex CLI Command Reference

Complete reference for OpenAI Codex CLI commands, flags, and environment variables.
Based on the official Codex CLI documentation at https://developers.openai.com/codex/cli/reference.

## Subcommands

| Command | Alias | Description |
|---------|-------|-------------|
| `codex` | | Launch interactive terminal UI (TUI) |
| `codex exec` | `codex e` | Run non-interactively (for scripts/CI) |
| `codex login` | | Authenticate with OpenAI |
| `codex logout` | | Remove stored credentials |
| `codex cloud` | | Interact with Codex Cloud tasks |
| `codex cloud exec` | | Submit a cloud task directly |
| `codex cloud list` | | List recent cloud tasks |
| `codex apply` | `codex a` | Apply diff from a cloud task to local repo |
| `codex completion` | | Generate shell completion scripts |
| `codex resume` | | Resume a previous session |
| `codex sandbox` | | Manage sandbox settings |

## Global Flags

These flags apply to `codex` and propagate to subcommands. Place them after the subcommand.

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--model` | `-m` | string | Model to use (default: `gpt-5-codex`) |
| `--full-auto` | | boolean | Enable full autonomous mode (`--ask-for-approval on-request` + `--sandbox workspace-write`) |
| `--ask-for-approval` | `-a` | enum | Approval level: `untrusted`, `on-request`, `never` |
| `--sandbox` | `-s` | enum | Sandbox level: `read-only`, `workspace-write`, `danger-full-access` |
| `--add-dir` | | path | Add extra directory to agent context |
| `--cd` | `-C` | path | Change working directory before running |
| `--config` | `-c` | key=value | Override a config.toml setting |
| `--profile` | `-p` | string | Use a named profile from config.toml |
| `--image` | `-i` | path | Attach image file(s) to the prompt |
| `--search` | | boolean | Enable live web search (default: cached) |
| `--enable` | | feature | Enable a feature flag (`-c features.<name>=true`) |
| `--disable` | | feature | Disable a feature flag |
| `--no-alt-screen` | | boolean | Disable TUI alternate screen |
| `--oss` | | boolean | Use open-source model provider |
| `--dangerously-bypass-approvals-and-sandbox` | `--yolo` | boolean | Bypass ALL safety (DANGEROUS) |

## Exec-Specific Flags

These flags only apply to `codex exec`:

| Flag | Short | Type | Description |
|------|-------|------|-------------|
| `--json` | | boolean | Output JSON Lines stream to stdout |
| `--output-last-message` | `-o` | path | Write final agent message to file |
| `--output-schema` | | path | JSON schema for structured output |
| `--ephemeral` | | boolean | Don't persist session rollout files |
| `--color` | | enum | Color output: `always`, `never`, `auto` |
| `--skip-git-repo-check` | | boolean | Run outside a git repository |

## Approval Modes (Interactive)

In the interactive TUI, use `/permissions` to switch modes:

| Mode | Description | Use Case |
|------|-------------|----------|
| **Auto** (default) | Reads, edits, runs commands in working dir; asks before out-of-scope | Daily development |
| **Read-only** | Browse files only, no changes or commands | Analysis, investigation |
| **Full Access** | No restrictions including network; no prompts | Trusted environments only |

## Sandbox Levels

| Level | Flag | Description |
|-------|------|-------------|
| `read-only` | `-s read-only` | Default for `codex exec`; can only read files |
| `workspace-write` | `-s workspace-write` | Can write within working directory |
| `danger-full-access` | `-s danger-full-access` | Unrestricted file system access |

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | Your OpenAI API key |
| `OPENAI_BASE_URL` | No | Custom API endpoint URL |
| `OPENAI_ORG_ID` | No | Organization ID for API requests |

## Command Patterns

### Interactive TUI
```bash
codex                                    # Start interactive session
codex "start with a prompt"              # Start with initial prompt
codex --full-auto                        # Interactive with full access
codex -m o4-mini                         # Use specific model
codex -i screenshot.png "fix this UI"    # Attach image
codex --search "find latest docs"        # Enable live web search
```

### Non-Interactive (codex exec)
```bash
# Basic task (read-only sandbox by default)
codex exec "summarize the repo structure"

# Full-auto: can edit files and run commands
codex exec --full-auto "fix the failing tests"

# Full-auto with workspace write access
codex exec --full-auto -s workspace-write "refactor the auth module"

# Specify model
codex exec -m o4-mini "analyze this codebase"

# Change working directory
codex exec -C /path/to/project "review the code"

# Add extra directory to context
codex exec --add-dir ../shared-lib "check shared utility usage"

# JSON Lines output for piping
codex exec --json "summarize the repo" | jq

# Save final message to file
codex exec -o result.md "generate release notes"

# Ephemeral (don't persist session)
codex exec --ephemeral "quick analysis"

# Structured output with schema
codex exec --output-schema schema.json "extract API endpoints"
```

### Authentication
```bash
# Interactive login
codex login

# API key login (for CI)
codex login --api-key "$OPENAI_API_KEY"

# Or set environment variable
export OPENAI_API_KEY="sk-..."
```

## Configuration

### User Config: `~/.codex/config.toml`
```toml
model = "o4-mini"

[sandbox]
level = "workspace-write"

# Named profiles
[profiles.ci]
model = "gpt-4o"
```

### Project Instructions: `AGENTS.md`
Place in your project root. Codex reads it automatically.

### Per-Invocation Override
```bash
codex exec -c model="gpt-4o" "task"
codex exec -p ci "task"               # Use named profile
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

### Test Generation
```bash
codex exec --full-auto \
  "generate comprehensive unit tests for src/utils.js"
```

### Debugging
```bash
codex exec "analyze error.log and src/broken.js, identify root cause and suggest fix"
```

### CI/CD Auto-Fix
```bash
codex exec --full-auto --sandbox workspace-write \
  "run tests, identify failures, and fix them"
```

## Shell Completions

```bash
codex completion bash    # Bash
codex completion zsh     # Zsh
codex completion fish    # Fish

# Example: add to ~/.zshrc
eval "$(codex completion zsh)"
```

## Troubleshooting

```bash
# Check installation
codex --help

# Verify authentication
codex login

# Test basic functionality
codex exec "list files in current directory"
```

## Best Practices

1. **Start with read-only** - Default `codex exec` is safest
2. **Use `--full-auto` deliberately** - Only when edits are needed
3. **Prefer `workspace-write`** over `danger-full-access`
4. **Use version control** - Commit before major operations
5. **Reference files in prompts** - Codex reads the repo automatically
6. **Use AGENTS.md** - For persistent project-level instructions
