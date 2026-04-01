---
name: python-conventions
description: Apply this workspace's Python coding standards when writing, reviewing, or refactoring Python code. Use when the user asks to write Python, review code quality, generate tests, or check code against project standards.
---

# Python Conventions Skill

This skill packages the coding standards for this workspace. Claude loads these rules automatically whenever a task involves writing or reviewing Python code.

## Core Rules

- **PEP 8**: All code must follow PEP 8 style guidelines
- **Type hints**: Required on all function signatures (`def fn(x: int) -> str:`)
- **Docstrings**: Every function must have a one-line docstring
- **Error handling**: Never use bare `except:` — always catch specific exceptions
- **Testing**: Use plain `pytest` functions — never `unittest.TestCase`

## Naming Conventions

| Item                | Convention         | Example             |
| ------------------- | ------------------ | ------------------- |
| Files               | `snake_case`       | `data_processor.py` |
| Classes             | `PascalCase`       | `DataProcessor`     |
| Functions/variables | `snake_case`       | `get_user_name`     |
| Constants           | `UPPER_SNAKE_CASE` | `MAX_RETRIES`       |

## Test Naming Pattern

Name every test: `test_<function_name>_<scenario>`

```python
def test_calculate_average_empty_list():
    """Verify that an empty list raises ValueError."""
    ...

def test_calculate_average_happy_path():
    """Verify correct average for a normal list of numbers."""
    ...
```

Cover at least three scenarios per function: happy path, edge case, error/exception.

## Canonical Code Example

```python
MAX_RETRIES: int = 3  # UPPER_SNAKE_CASE constant


class DataProcessor:  # PascalCase class
    def process_items(self, items: list[str]) -> list[str]:  # type hints required
        """Filter and normalize the provided list of items."""  # one-line docstring
        try:
            return [item.strip().lower() for item in items if item]
        except AttributeError as exc:  # specific exception — never bare except
            raise ValueError(f"Items must be strings: {exc}") from exc
```

## Additional Reference

- For lint validation, see [scripts/lint_check.py](scripts/lint_check.py)
- For the full test template, ask for the `add-tests` prompt
