# Copilot Instructions for Research.CodingAgents

<!--
  THIS IS AN INSTRUCTIONS FILE.
  Everything written here is injected as context into EVERY Copilot Chat conversation
  in this workspace, automatically — no slash command, no @mention needed.
  Think of it as "always-on" system context for your AI pair programmer.
-->

## Project Context

This is a learning workspace for exploring GitHub Copilot features:

- slash commands, prompts, instructions, and agents.

## Coding Standards

- **Language**: Prefer Python unless another language is explicitly requested.
- **Style**: Follow PEP 8 for Python. Use type hints on all function signatures.
- **Testing**: All functions should have at least one unit test using `pytest`.
- **Documentation**: Every function must have a one-line docstring.
- **Error handling**: Never use bare `except:` — always catch specific exceptions.

## Response Style

- Keep explanations concise. Prefer bullet points over long prose.
- When generating code, always explain _why_ a design decision was made.
- When fixing bugs, describe what the root cause was before showing the fix.

## Conventions

- File names use `snake_case`.
- Class names use `PascalCase`.
- Constants use `UPPER_SNAKE_CASE`.
