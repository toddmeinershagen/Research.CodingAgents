---
agent: "edit"
description: "Add a docstring to every function in the current file that is missing one."
---

Scan the current file and add a **one-line Google-style docstring** to every function or method that does not already have one.

**Rules:**

- Only add docstrings — do not change any logic.
- Format: `"""Verb phrase describing what the function does."""`
- If a function already has a docstring, leave it untouched.
- Keep it concise — one line maximum.

File to update:
${file}
