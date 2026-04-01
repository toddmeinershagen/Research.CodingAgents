---
agent: "edit"
description: "Add pytest unit tests for the selected code following project conventions."
---

Your goal is to write `pytest` unit tests for the selected function(s).

**Rules:**

- Import the module under test using relative imports.
- Name test functions `test_<function_name>_<scenario>`.
- Cover at least: happy path, edge case, and one error/exception case.
- Use `pytest.raises` for exception assertions.
- Add a one-line docstring to each test function explaining what it verifies.
- Do NOT use `unittest.TestCase` — use plain `pytest` functions only.

Selected code to test:
${selection}
