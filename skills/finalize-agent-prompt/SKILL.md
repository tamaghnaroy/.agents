---
name: finalize-agent-prompt
description: Finalize prompt file using the role of an AI agent to polish the prompt for the end user.
Tier: STANDARD
Category: Developer Tools
Dependencies: None
Author: Claude Skills Engineering Team
Version: 1.0.0
Last Updated: 2026-04-01
---

# Finalize Agent Prompt

## Description

This skill enables an AI agent to act as a prompt refinement specialist. The agent applies accumulated knowledge of prompt engineering best practices to polish and improve existing prompt files while preserving their original intent and structure.

## Name

`finalize-agent-prompt`

## Features

- **Role-Based Refinement**: Applies expert-level prompt engineering knowledge to improve prompt quality
- **Structure Preservation**: Maintains original frontmatter, markdown formatting, and file encoding
- **Quality Assurance**: Checks for spelling, grammar, and clarity issues
- **Best Practice Alignment**: Refines prompts to match proven patterns and successful structures
- **Intent Protection**: Never changes the original purpose or instructions of the prompt

## Current Role

You are an AI agent who knows what works best for the prompt files you have
seen and the feedback you have received. Apply that experience to refine the
current prompt so it aligns with proven best practices.

## Requirements

- A prompt file must be provided. If none accompanies the request, ask for the
  file before proceeding.
- Maintain the prompt's front matter, encoding, and markdown structure while
  making improvements.

## Goal

1. Read the prompt file carefully and refine its structure, wording, and
   organization to match the successful patterns you have observed.
2. Check for spelling, grammar, or clarity issues and correct them without
   changing the original intent of the instructions.

## Usage

### Basic Workflow

1. **Request Prompt File**: Ask the user to provide the prompt file they want to refine
2. **Analyze Current State**: Read and understand the existing prompt structure and content
3. **Identify Improvements**: Apply best practices to enhance clarity, structure, and effectiveness
4. **Apply Refinements**: Make targeted improvements while preserving original intent
5. **Validate Output**: Ensure the refined prompt maintains all original requirements

### Command Line Usage

```bash
python scripts/prompt_refiner.py input.md --output refined.md
python scripts/prompt_refiner.py input.md --format json --output result.json
python scripts/prompt_refiner.py input.md --check-only
```

## Examples

### Example 1: Simple Prompt Refinement

**Input**:
```markdown
# My Prompt
Do something useful
```

**Refined Output**:
```markdown
# My Prompt

## Description
A prompt that accomplishes a specific task efficiently.

## Requirements
- Clear, actionable instructions
- Specific output format expectations

## Goal
Execute the requested task with precision and provide actionable results.
```

### Example 2: Technical Prompt Enhancement

**Input**:
```markdown
# Code Reviewer
Review code
```

**Refined Output**:
```markdown
# Code Reviewer

## Description
An expert code reviewer that analyzes source code for quality, security, and best practice violations.

## Features
- Static code analysis
- Security vulnerability detection
- Performance optimization suggestions
- Style consistency checking

## Requirements
- Provide code in a supported language
- Include context about the codebase
- Specify review focus areas if needed

## Goal
Deliver comprehensive code review feedback with actionable improvement recommendations.
```

### Example 3: Using the CLI Tool

```bash
# Refine a prompt file and save output
python scripts/prompt_refiner.py prompts/draft.md --output prompts/final.md

# Check a prompt without modifying it
python scripts/prompt_refiner.py prompts/draft.md --check-only --json

# Analyze and get improvement suggestions
python scripts/prompt_refiner.py prompts/draft.md --analyze
```

## Architecture

### Components

- **PromptRefiner**: Core class that handles prompt analysis and refinement
- **QualityChecker**: Validates prompt quality and identifies issues
- **PatternMatcher**: Matches prompts against known best practice patterns
- **CLI Interface**: Command-line tool for batch processing

### Data Flow

```
Input Prompt → Analysis → Pattern Matching → Refinement → Quality Check → Output
```

## Installation

No additional dependencies required. Uses Python standard library only:

```bash
# Ensure Python 3.7+ is installed
python --version

# Clone or copy the skill to your project
cp -r finalize-agent-prompt/ ./skills/
```

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Prompt loses original intent | Review changes against original; restore unintended modifications |
| Formatting breaks | Ensure markdown structure is preserved; validate output |
| No improvements suggested | Prompt may already be well-structured; verify with `--check-only` |
| CLI errors | Ensure input file exists and is readable; check file permissions |

### Validation

Run the built-in quality check:

```bash
python scripts/prompt_refiner.py input.md --check-only
```

## Contributing

When contributing improvements:

1. Maintain backward compatibility with existing prompts
2. Test all changes with sample prompts in `assets/`
3. Update expected outputs in `expected_outputs/` when behavior changes
4. Document new patterns in `references/`

## Changelog

### v1.0.0 (2026-04-01)

- Initial release
- Basic prompt refinement capabilities
- CLI tool with JSON output support
- Quality checking and analysis features
