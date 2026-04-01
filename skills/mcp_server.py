"""
A minimal MCP (Model Context Protocol) server that exposes two custom skills to Copilot.

Skills provided:
  - get_project_stats: counts lines of Python code in the exercises/ folder
  - validate_snake_case: checks whether a list of names follow snake_case convention

Run via: python skills/mcp_server.py
Registered in: .vscode/mcp.json
"""

import json
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# MCP protocol helpers (minimal stdio implementation — no extra dependencies)
# ---------------------------------------------------------------------------

def send(obj: dict) -> None:
    """Write a JSON-RPC object to stdout and flush."""
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


def recv() -> dict:
    """Read one JSON-RPC line from stdin."""
    line = sys.stdin.readline()
    if not line:
        sys.exit(0)
    return json.loads(line.strip())


# ---------------------------------------------------------------------------
# Tool implementations — these are the actual "skills"
# ---------------------------------------------------------------------------

def get_project_stats() -> str:
    """Count total lines of Python code under exercises/."""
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


def validate_snake_case(names: list[str]) -> str:
    """Check each name in the list for snake_case compliance."""
    pattern = re.compile(r"^[a-z][a-z0-9_]*$")
    results = []
    for name in names:
        ok = bool(pattern.match(name))
        status = "✅" if ok else "❌"
        results.append(f"{status} `{name}`")
    return "\n".join(results)


# ---------------------------------------------------------------------------
# MCP dispatch loop
# ---------------------------------------------------------------------------

TOOLS = {
    "get_project_stats": {
        "description": "Count the number of Python files and total lines in the exercises/ folder.",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    "validate_snake_case": {
        "description": "Check whether each provided name follows snake_case naming convention.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "names": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of identifiers to validate.",
                }
            },
            "required": ["names"],
        },
    },
}


def handle(request: dict) -> dict | None:
    """Dispatch an incoming JSON-RPC request and return a response dict."""
    method = request.get("method")
    req_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "research-skills", "version": "1.0.0"},
            },
        }

    if method == "tools/list":
        tool_list = [
            {"name": name, **meta} for name, meta in TOOLS.items()
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": tool_list}}

    if method == "tools/call":
        tool_name = request["params"]["name"]
        args = request["params"].get("arguments", {})
        try:
            if tool_name == "get_project_stats":
                text = get_project_stats()
            elif tool_name == "validate_snake_case":
                text = validate_snake_case(args["names"])
            else:
                raise ValueError(f"Unknown tool: {tool_name}")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": text}]},
            }
        except (ValueError, KeyError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32600, "message": str(exc)},
            }

    # Notifications (no id) and unknown methods — no response needed
    return None


def main() -> None:
    """Run the MCP server loop, reading from stdin and writing to stdout."""
    while True:
        request = recv()
        response = handle(request)
        if response is not None:
            send(response)


if __name__ == "__main__":
    main()
