# Finalize Agent Prompt

A skill that enables an AI agent to act as a prompt refinement specialist, applying best practices to polish and improve existing prompt files.

## Quick Start

1. **Request a prompt file** from the user to refine
2. **Analyze the prompt** for structure, clarity, and completeness
3. **Apply refinements** using proven prompt engineering patterns
4. **Validate output** ensures original intent is preserved

## Installation

No dependencies required. Uses Python standard library only.

```bash
# Ensure Python 3.7+ is installed
python --version
```

## Usage

### CLI Tool

```bash
# Refine a prompt file
python scripts/prompt_refiner.py input.md --output refined.md

# Check without modifying
python scripts/prompt_refiner.py input.md --check-only

# Get analysis in JSON format
python scripts/prompt_refiner.py input.md --analyze --json
```

### As an AI Agent Role

When invoked, the skill provides the agent with this role:

> "You are an AI agent who knows what works best for the prompt files you have seen and the feedback you have received. Apply that experience to refine the current prompt so it aligns with proven best practices."

## Features

- Role-based prompt refinement
- Structure preservation (frontmatter, markdown, encoding)
- Quality assurance (spelling, grammar, clarity)
- Best practice pattern matching
- Intent protection (never changes original purpose)

## Documentation

See [SKILL.md](./SKILL.md) for complete documentation including:
- Detailed feature descriptions
- Usage examples
- Architecture overview
- Troubleshooting guide

## Files

- `SKILL.md` - Full skill documentation
- `README.md` - This file
- `scripts/prompt_refiner.py` - CLI tool for prompt refinement
- `assets/` - Sample prompt files for testing
- `expected_outputs/` - Expected refined outputs
- `references/` - Prompt engineering best practices

## Version

1.0.0 - Initial release
