---
name: codex-cli-user
tier: STANDARD
category: engineering
dependencies: Python Standard Library Only
author: borghei
version: 1.0.0
description: >
  This skill should be used when the user asks to "use Codex CLI", "run Codex",
  "execute codex command", "setup Codex CLI", "configure codex", "work with Codex",
  "Codex CLI tutorial", "Codex CLI guide", or "how to use Codex".
  Provides expert guidance on OpenAI Codex CLI installation, configuration,
  daily workflows, command patterns, approval modes, and skill management.
license: MIT + Commons Clause
metadata:
  domain: development-tools
  updated: 2026-04-01
  tags: [openai-codex, codex-cli, cli-tools, ai-coding, developer-productivity]
---

# Codex CLI User

Expert guidance for using OpenAI Codex CLI: installation, configuration, command patterns, approval modes, file handling, and productivity workflows.

## Name

Codex CLI User

## Description

This skill provides comprehensive guidance for daily usage of the OpenAI Codex CLI tool. It covers everything from initial installation and API configuration to advanced command patterns, approval mode selection, file context management, and effective prompt engineering for AI-assisted coding. Whether you are new to Codex CLI or looking to optimize your workflows, this skill offers practical examples, best practices, and troubleshooting guidance.

## Features

- **Installation & Setup**: Step-by-step installation via npm, API key configuration, and environment verification
- **Configuration Management**: Approval modes (Auto, Read-only, Full Access), model selection, and config.toml settings
- **Command Patterns**: Interactive TUI, `codex exec` for scripting, output handling, and piping
- **Approval Mode Deep Dive**: Understanding when and how to use each approval level safely
- **Context Management**: Working directory, `--add-dir`, `AGENTS.md`, and project-level instructions
- **Non-Interactive Mode**: Using `codex exec` for CI/CD, scripting, and automation
- **Productivity Workflows**: Common patterns for refactoring, debugging, code review, and scaffolding
- **Troubleshooting**: Common errors, debugging tips, and resolution steps

## Usage

### Quick Start

```bash
# Install Codex CLI globally
npm install -g @openai/codex

# Authenticate (interactive login or API key)
codex login
# Or set env var
export OPENAI_API_KEY="sk-..."

# Start interactive TUI session
codex

# Run a non-interactive task
codex exec "explain the main function in src/app.js"
```

### Daily Usage Patterns

```bash
# Non-interactive task (read-only sandbox by default)
codex exec "refactor the authentication module to use JWT"

# Full-auto mode - can edit files and run commands
codex exec --full-auto "add error handling to all API calls"

# Full-auto with sandbox write access
codex exec --full-auto --sandbox workspace-write "set up test infrastructure"

# Specify a model
codex exec -m o4-mini "review this codebase"

# Machine-readable JSON output
codex exec --json "summarize the repo structure" | jq

# Save final message to file
codex exec -o result.md "generate release notes for the last 10 commits"
```

### Workflow Examples

**Code Refactoring:**
```bash
# Full-auto to apply edits directly
codex exec --full-auto \
  "convert src/legacy.js to use async/await and add JSDoc comments"
```

**Debugging:**
```bash
# Read-only by default, safe for investigation
codex exec "analyze error.log and src/broken.py, suggest a fix"
```

**Code Review:**
```bash
# Pipe output to a review file
codex exec -o review.md \
  "review src/feature.js for security issues and best practices"
```

## Examples

### Example 1: First-Time Setup

**Scenario**: New developer setting up Codex CLI for the first time.

```bash
# Step 1: Install via npm
npm install -g @openai/codex

# Step 2: Authenticate
codex login
# Or use API key directly:
export OPENAI_API_KEY="sk-your-key-here"

# Step 3: Start interactive session
codex

# Step 4: Test non-interactive mode
codex exec "list all files in current directory"

# Step 5: Check available options
codex --help
```

### Example 2: Refactoring with Full-Auto

**Scenario**: Refactoring a specific module with write access.

```bash
# Full-auto lets Codex edit files and run commands
codex exec --full-auto \
  "refactor src/user-service.js to use dependency injection, \
   update src/database.js accordingly, and add unit tests"

# Or with workspace-write sandbox for broader access
codex exec --full-auto --sandbox workspace-write \
  "refactor the user service module and update all related tests"
```

### Example 3: Working with AGENTS.md

**Scenario**: Providing project-level instructions to Codex.

```markdown
# AGENTS.md (in project root)
## Code Style
- Use TypeScript strict mode
- Prefer async/await over callbacks
- All functions must have JSDoc comments

## Testing
- Use Jest for unit tests
- Maintain >80% code coverage
```

```bash
# Codex automatically reads AGENTS.md in the repo
codex exec "audit src/auth.js for security vulnerabilities"

# Config lives in ~/.codex/config.toml
cat ~/.codex/config.toml
```

### Example 4: Approval and Sandbox Modes

**Scenario**: Choosing the right permission level for different tasks.

```bash
# Default: read-only sandbox (safest for analysis)
codex exec "analyze the database query performance"

# Full-auto: can edit files and run commands in working dir
codex exec --full-auto "fix all typos in comments"

# Full-auto + workspace-write: broader write access
codex exec --full-auto --sandbox workspace-write \
  "generate unit tests for all exported functions"

# YOLO mode: bypass all safety (DANGEROUS - use in containers only)
codex exec --dangerously-bypass-approvals-and-sandbox \
  "set up the entire development environment"
```

## Core Concepts

### Approval Modes

Codex CLI has three approval modes that control how changes are applied:

| Mode | CLI Flag / Setting | Description | Use Case |
|------|-------------------|-------------|----------|
| **Auto** (default) | Default in interactive | Reads, edits, runs commands in working dir; asks before out-of-scope actions | Daily development, most tasks |
| **Read-only** | Default for `codex exec` | Consultative mode; browses files but won't change anything | Analysis, code review, investigation |
| **Full Access** | `--full-auto` | Fully autonomous including network access; no confirmation prompts | CI/CD, sandboxed environments, containers |

In interactive mode, use `/permissions` to switch modes. For `codex exec`, use `--full-auto` to enable write access.

**Sandbox levels** control file system access:

| Sandbox | Flag | Description |
|---------|------|-------------|
| **read-only** | `-s read-only` (default for exec) | Can only read files |
| **workspace-write** | `-s workspace-write` | Can write within the working directory |
| **danger-full-access** | `-s danger-full-access` | Unrestricted file system access (use in containers only) |

**Recommendation**: Use default read-only for analysis, `--full-auto` for trusted edits, and `--full-auto --sandbox workspace-write` for broader changes.

### Context Management

Codex automatically reads files in the current working directory (git repository). You control context through:

```bash
# Codex reads the current repo by default
codex exec "explain the main function in src/main.py"

# Change working directory
codex exec -C /path/to/project "review the authentication flow"

# Add additional directories to context
codex exec --add-dir ../shared-lib "review shared utilities usage"

# Provide project instructions via AGENTS.md
# Place AGENTS.md in your project root with coding standards,
# architecture notes, and task-specific instructions
```

**Best Practice**: Reference specific files in your prompt. Codex can read them from the repo. Use `AGENTS.md` to provide persistent project-level instructions.

### Configuration

Codex CLI is configured via `~/.codex/config.toml` and project-level `AGENTS.md` files:

```toml
# ~/.codex/config.toml
model = "o4-mini"

[sandbox]
level = "workspace-write"
```

```bash
# Override config per invocation
codex exec -c model="gpt-4o" "summarize this repo"

# Use a named profile
codex exec -p my-profile "run the task"
```

Codex also supports **MCP (Model Context Protocol)** for integrating external tools and context sources. Configure MCP servers in your `config.toml`.

## Command Reference

### Global Flags

| Flag | Short | Description | Example |
|------|-------|-------------|---------|
| `--model` | `-m` | Specify the model to use | `codex exec -m o4-mini "task"` |
| `--full-auto` | | Enable full autonomous mode | `codex exec --full-auto "task"` |
| `--sandbox` | `-s` | Set sandbox level | `codex exec -s workspace-write "task"` |
| `--add-dir` | | Add extra directory to context | `codex exec --add-dir ../lib "task"` |
| `--cd` | `-C` | Change working directory | `codex exec -C /path "task"` |
| `--config` | `-c` | Override config key=value | `codex exec -c model="gpt-4o" "task"` |
| `--profile` | `-p` | Use a named config profile | `codex exec -p my-profile "task"` |
| `--image` | `-i` | Attach image(s) to prompt | `codex -i screenshot.png "fix this UI"` |
| `--search` | | Enable live web search | `codex --search "find latest API docs"` |
| `--yolo` | | Bypass all safety (DANGEROUS) | `codex exec --yolo "task"` |

### Exec-Specific Flags

| Flag | Short | Description | Example |
|------|-------|-------------|---------|
| `--json` | | JSON Lines output stream | `codex exec --json "task" \| jq` |
| `--output-last-message` | `-o` | Save final message to file | `codex exec -o out.md "task"` |
| `--ephemeral` | | Don't persist session files | `codex exec --ephemeral "task"` |
| `--output-schema` | | Structured output schema file | `codex exec --output-schema schema.json "task"` |

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | `export OPENAI_API_KEY="sk-..."` |
| `OPENAI_BASE_URL` | Custom API endpoint URL | `export OPENAI_BASE_URL="https://..."` |
| `OPENAI_ORG_ID` | Organization ID | `export OPENAI_ORG_ID="org-..."` |

## Workflows

### Workflow 1: Code Review

```bash
# Read-only analysis (default for exec) - safe for review
codex exec -o review.md \
  "review src/auth.js and src/middleware.js for security vulnerabilities"

# Review the output
cat review.md
```

### Workflow 2: Bug Investigation

```bash
# Step 1: Analyze (read-only, safe)
codex exec "analyze error.log and src/broken.py, identify the root cause"

# Step 2: Apply fix (needs write access)
codex exec --full-auto \
  "fix the null pointer issue on line 42 of src/broken.py"
```

### Workflow 3: Feature Implementation

```bash
# Step 1: Plan (read-only)
codex exec -o plan.md \
  "design an implementation plan for adding user profiles to src/"

# Step 2: Implement (full-auto for edits)
codex exec --full-auto \
  "add the UserProfile class with validation methods to src/"
```

### Workflow 4: Test Generation

```bash
# Full-auto to create/edit test files
codex exec --full-auto \
  "add comprehensive unit tests for src/calculator.js in tests/calculator.test.js"
```

## Best Practices

### Safety First

1. **Start with read-only** - Use default `codex exec` (read-only sandbox) for analysis
2. **Use `--full-auto` deliberately** - Only enable when you need Codex to make changes
3. **Use version control** - Commit changes before running Codex tasks
4. **Prefer `--sandbox workspace-write`** over `danger-full-access`

### Effective Prompting

1. **Be specific** - "Refactor authentication" vs "Move JWT validation into a middleware function"
2. **Provide context** - Reference related files, existing patterns, or constraints
3. **Request verification** - Ask Codex to explain its changes or provide tests
4. **Iterate** - Break large tasks into smaller, verifiable steps

### Context Management

1. **Use AGENTS.md** - Document coding standards, architecture, and conventions in your repo
2. **Reference files in prompts** - Mention specific file paths in your task description
3. **Use `--add-dir`** - When you need Codex to see files outside the working directory
4. **Use `-C`** - To point Codex at a specific project directory

### Team Collaboration

1. **Share AGENTS.md** - Commit project instructions to version control
2. **Use config profiles** - Create named profiles in `~/.codex/config.toml` for different projects
3. **Review Codex changes** - Treat AI-generated code like peer code in reviews
4. **Share effective prompts** - Build a library of prompts that work well for your codebase

## Troubleshooting

### Installation Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| `codex: command not found` | npm global bin not in PATH | Add npm global bin to PATH or use `npx @openai/codex` |
| `permission denied` during install | npm permissions issue | Use `npx` instead, or fix npm permissions |

### API Key Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| `API key not configured` | OPENAI_API_KEY not set | `export OPENAI_API_KEY="sk-..."` or add to shell profile |
| `Invalid API key` | Key is wrong or expired | Verify key in OpenAI dashboard, generate new key if needed |

### Execution Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| Changes not applied | Running in read-only sandbox | Use `--full-auto` to enable edits |
| `git repo required` | Not in a git repository | Initialize git or use `--skip-git-repo-check` |
| Shell command rejected | Sandbox restrictions | Use `--full-auto --sandbox workspace-write` |
| MCP server failed | Required MCP server not running | Check MCP config in `config.toml` |

### Performance Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| Slow response | Large context or complex task | Reduce file context, break task into smaller steps |
| Rate limit errors | Too many requests | Add delays between commands, consider API tier upgrade |

## Advanced Topics

### Custom Configuration

Persist defaults in `~/.codex/config.toml`:

```toml
# ~/.codex/config.toml
model = "o4-mini"

[sandbox]
level = "workspace-write"

# Named profiles
[profiles.ci]
model = "gpt-4o"
```

### CI/CD Integration

```yaml
# .github/workflows/codex-review.yml
name: Codex Code Review
on: [pull_request]
jobs:
  review:
    runs-on: ubuntu-latest
    env:
      OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "20"
      - name: Install Codex
        run: npm i -g @openai/codex
      - name: Authenticate
        run: codex login --api-key "$OPENAI_API_KEY"
      - name: Run Codex review
        run: |
          codex exec --full-auto --sandbox workspace-write \
            "review the changes for security issues and fix any found"
```

### Scripting with Codex

```bash
#!/bin/bash
# codex-refactor.sh - Batch refactoring script

for file in src/*.js; do
  echo "Processing $file..."
  codex exec --full-auto \
    "in $file, convert var declarations to const/let"
done
```

## Success Criteria

- Successfully install and authenticate Codex CLI
- Use interactive TUI and `codex exec` non-interactive mode appropriately
- Understand and apply correct sandbox and approval settings
- Configure `~/.codex/config.toml` and project `AGENTS.md`
- Apply best practices for safety and code quality
- Troubleshoot common installation and runtime issues
- Integrate Codex CLI into CI/CD and scripting workflows

## Scope & Limitations

**This skill covers:**
- OpenAI Codex CLI installation, authentication, and daily usage
- Interactive TUI mode and `codex exec` non-interactive mode
- Approval modes, sandbox levels, and safety configuration
- `AGENTS.md`, `config.toml`, and MCP configuration
- Productivity workflows for common development tasks
- CI/CD integration and scripting patterns

**This skill does NOT cover:**
- Writing Codex-compatible skills or converting existing skills (see codex-cli-specialist)
- OpenAI API pricing, billing, or account management (refer to OpenAI documentation)
- Codex Cloud tasks in depth (see official Codex Cloud docs)
- Advanced prompt engineering theory (see prompt-engineering-patterns skill)
- Language-specific coding patterns (see domain-specific skills)

## Integration Points

| Related Skill | Integration | Use Case |
|--------------|-------------|----------|
| codex-cli-specialist | Skill authoring and conversion | When you need to create or convert skills for Codex |
| code-reviewer | Using code-reviewer skill in Codex CLI | Running automated code reviews |
| senior-fullstack | Full-stack development with Codex | Building complete applications |
| prompt-engineering-patterns | Advanced prompting techniques | Optimizing prompts for better results |

---

## Quick Reference Card

```bash
# Installation & Auth
npm install -g @openai/codex
codex login

# Interactive TUI
codex
codex "start with a prompt"

# Non-interactive (codex exec)
codex exec "task description"                    # read-only (default)
codex exec --full-auto "task"                     # can edit & run commands
codex exec --full-auto -s workspace-write "task"  # broader write access
codex exec --json "task" | jq                     # machine-readable output
codex exec -o result.md "task"                    # save final message
codex exec -m o4-mini "task"                      # specify model
codex exec -C /path/to/project "task"             # change working dir
codex exec --add-dir ../lib "task"                # add extra context dir
codex exec --ephemeral "task"                     # don't persist session

# Help
codex --help
```

**Approval Modes (interactive):**
- **Auto** (default): Edits and commands in working dir, asks for out-of-scope
- **Read-only**: Browse only, no changes
- **Full Access**: No restrictions (use sparingly)

**Configuration:**
- User config: `~/.codex/config.toml`
- Project instructions: `AGENTS.md` (in repo root)
- Per-invocation: `-c key=value`
