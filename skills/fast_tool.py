"""
Tier 3 example: Custom MCP tool using FastMCP — high-level, decorator-based.
This is the recommended approach for most custom skills.

Install: pip install fastmcp
Run via: python skills/fast_tool.py
Register in .vscode/mcp.json under "research-skills-fast"

Compare with mcp_server.py (Tier 4) — same capabilities, ~80% less boilerplate.
"""

from pathlib import Path
import re

from fastmcp import FastMCP

mcp = FastMCP("research-skills-fast")


@mcp.tool()
def get_project_stats() -> str:
    """Count the number of Python files and total lines in the exercises/ folder."""
    root = Path(__file__).parent.parent / "exercises"
    total_lines = 0
    file_count = 0
    for py_file in root.rglob("*.py"):
        lines = py_file.read_text(encoding="utf-8").splitlines()
        total_lines += len(lines)
        file_count += 1
    return (
        f"Found {file_count} Python file(s) in exercises/ "
        f"with {total_lines} total lines."
    )


@mcp.tool()
def validate_snake_case(names: list[str]) -> str:
    """Check whether each provided name follows snake_case naming convention."""
    pattern = re.compile(r"^[a-z][a-z0-9_]*$")
    results = []
    for name in names:
        ok = bool(pattern.match(name))
        status = "✅" if ok else "❌"
        results.append(f"{status} `{name}`")
    return "\n".join(results)


if __name__ == "__main__":
    mcp.run()
