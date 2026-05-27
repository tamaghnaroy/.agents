# AGENTS.md - Example Project Instructions for Codex CLI

## Project Overview
This is a Node.js web application using Express.js with a PostgreSQL database.

## Code Style
- Use TypeScript strict mode for all new files
- Prefer async/await over callbacks and raw promises
- All exported functions must have JSDoc comments
- Use named exports, avoid default exports
- Maximum line length: 100 characters

## Architecture
- **src/routes/**: Express route handlers
- **src/services/**: Business logic layer
- **src/models/**: Database models (Sequelize ORM)
- **src/middleware/**: Express middleware
- **src/utils/**: Shared utility functions

## Testing
- Use Jest for unit tests, Supertest for integration tests
- Test files go in `__tests__/` directories next to source files
- Maintain >80% code coverage
- Name test files: `<module>.test.ts`

## Security
- Never log sensitive data (API keys, passwords, tokens)
- Use parameterized queries for all database operations
- Validate all user input with Zod schemas
- Apply rate limiting to all public endpoints

## Git Conventions
- Branch format: `feature/<ticket>-<short-description>`
- Commit format: `type(scope): description` (Conventional Commits)
- All PRs require at least one approval
