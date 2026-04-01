# GitHub Copilot Features: A Hands-On Guide

> **Workspace**: Research.CodingAgents  
> **Goal**: Understand and practice the 5 core Copilot building blocks through exercises.

---

## 🗺️ The Big Picture

| Feature                        | What it is                                                                                   | Scope                   | Who triggers it                                                               |
| ------------------------------ | -------------------------------------------------------------------------------------------- | ----------------------- | ----------------------------------------------------------------------------- |
| **Instructions**               | Always-on context injected into every chat                                                   | Workspace-wide behavior | Automatic — no trigger needed                                                 |
| **Slash Commands**             | Built-in actions (fix, explain, test, doc)                                                   | One-shot task           | You, in the chat prompt                                                       |
| **Prompts**                    | Reusable `.prompt.md` templates                                                              | Repeatable task         | You, via `/` in chat or Command Palette                                       |
| **Agents**                     | Specialized `@participant` with domain knowledge                                             | Domain-scoped Q&A       | You, via `@` in the chat prompt                                               |
| **MCP Tools**                  | Callable functions the AI invokes itself; built-in to Copilot or custom via JSON-RPC servers | Action/data capability  | The AI, automatically (Copilot + Claude Desktop + any MCP client)             |
| **Agent Skills** _(Anthropic)_ | Filesystem SKILL.md packages with instructions, scripts, and resources; progressively loaded | Domain expertise        | The AI, automatically when task matches description _(Claude ecosystem only)_ |

---

## 1. 📋 Instructions — "Always-On Rules"

**What they are:** A Markdown file that Copilot reads automatically on every chat message.  
**File:** [`.github/copilot-instructions.md`](.github/copilot-instructions.md)

**Think of it as:** The standing orders you give a new team member on day one.

**When to use:** Encoding team conventions, language preferences, testing requirements, or response style that should _always_ apply.

### 🧪 Exercise 1A — See instructions in action

Open the Copilot Chat panel and type:

```
Write a function that reverses a list.
```

Notice that Copilot:

- ✅ Uses Python (even though you didn't ask for it)
- ✅ Adds type hints
- ✅ Adds a docstring
- ✅ Suggests a `pytest` test

That behavior comes from `.github/copilot-instructions.md` — you didn't have to say anything.

### 🧪 Exercise 1B — Change a rule and observe

Temporarily edit `.github/copilot-instructions.md` and change:

```
- **Language**: Prefer Python unless another language is explicitly requested.
```

to:

```
- **Language**: Prefer TypeScript unless another language is explicitly requested.
```

Ask Copilot the same question again. It will switch to TypeScript. Then undo the change.

---

## 2. ⚡ Slash Commands — "Built-In One-Shot Actions"

**What they are:** Pre-built commands baked into Copilot Chat. No file needed.  
**How to use:** Type `/` in the Copilot Chat input to see the list.

**Common commands:**

| Command    | What it does                                  |
| ---------- | --------------------------------------------- |
| `/explain` | Explain selected code in plain English        |
| `/fix`     | Find and fix a bug in selected code           |
| `/tests`   | Generate unit tests for selected code         |
| `/doc`     | Add documentation/docstrings to selected code |
| `/new`     | Scaffold a new file or project                |

### 🧪 Exercise 2A — Fix a bug with `/fix`

1. Open [`exercises/sample_code.py`](exercises/sample_code.py)
2. Select the `calculate_average` function (lines 12–16)
3. In Copilot Chat, type:
   ```
   /fix
   ```
4. Copilot will identify the division-by-zero bug and suggest a fix.

### 🧪 Exercise 2B — Explain complex logic with `/explain`

1. In [`exercises/sample_code.py`](exercises/sample_code.py), select the entire `run_length_encode` function
2. In Copilot Chat, type:
   ```
   /explain
   ```
3. Read the breakdown. Notice it follows the "bullet points over prose" rule from instructions.

### 🧪 Exercise 2C — Generate tests with `/tests`

1. Select the `slugify` function in [`exercises/sample_code.py`](exercises/sample_code.py)
2. Type `/tests` in Copilot Chat
3. Copilot generates `pytest` tests automatically (because instructions say to use `pytest`).

### 🔑 Key insight

Slash commands are **stateless and one-shot**. They don't remember your preferences between uses. That's why instructions exist — to supply the context every time.

---

## 3. 📝 Prompts — "Reusable Custom Commands"

**What they are:** Markdown files in `.github/prompts/` that become custom slash commands.  
**File extension:** `.prompt.md`  
**How to use:** In Copilot Chat, type `/` and look for your custom prompt name, OR use `Run Prompt` from the Command Palette.

**Think of it as:** Writing your own `/fix` or `/tests`, tailored exactly to your team's needs.

**Available prompts in this workspace:**

| File                                                                                       | Triggered As        | Purpose                                            |
| ------------------------------------------------------------------------------------------ | ------------------- | -------------------------------------------------- |
| [`.github/prompts/add-tests.prompt.md`](.github/prompts/add-tests.prompt.md)               | `/add-tests`        | Generate tests with specific naming/coverage rules |
| [`.github/prompts/add-docstrings.prompt.md`](.github/prompts/add-docstrings.prompt.md)     | `/add-docstrings`   | Add missing docstrings to a whole file             |
| [`.github/prompts/explain-function.prompt.md`](.github/prompts/explain-function.prompt.md) | `/explain-function` | Explain a function with a structured breakdown     |

### 🧪 Exercise 3A — Run a custom prompt

1. Open [`exercises/sample_code.py`](exercises/sample_code.py)
2. Select the `celsius_to_fahrenheit` function
3. In Copilot Chat, type `/add-tests` and select your custom prompt
4. Compare the result with what plain `/tests` gave you in Exercise 2C

> **Why prompts over slash commands?** Your `/add-tests` prompt enforces _your_ naming convention (`test_<func>_<scenario>`), requires 3 coverage cases, and bans `unittest.TestCase`. The built-in `/tests` knows none of that.

### 🧪 Exercise 3B — Run a file-scope prompt

1. Make sure [`exercises/sample_code.py`](exercises/sample_code.py) is the active file
2. Open Copilot Chat and type `/add-docstrings`
3. Copilot will scan the entire file and add docstrings only to functions missing them

### 🧪 Exercise 3C — Write your own prompt

Create `.github/prompts/code-review.prompt.md` that:

- Reviews code for PEP 8 violations
- Flags any bare `except:` usage
- Suggests improvements

> **Hint:** Use the front-matter `agent: 'ask'` for review-only prompts (no edits).

### 🔑 Key insight

Prompts are **shareable** — commit them to git and your whole team gets the same custom commands. Instructions are also shareable, but prompts are _invoked on demand_, while instructions are _always active_.

---

## 4. 🤖 Agents — "Specialized Domain Experts"

**What they are:** Chat participants with deep knowledge of a specific domain.  
**How to use:** Type `@` in Copilot Chat to see available agents.

**Built-in agents:**

| Agent        | Domain                        | Example use                             |
| ------------ | ----------------------------- | --------------------------------------- |
| `@workspace` | Your entire codebase          | "Where is error handling done?"         |
| `@vscode`    | VS Code settings & extensions | "How do I configure a debugger?"        |
| `@terminal`  | Shell commands & output       | "Why did my last command fail?"         |
| `@github`    | GitHub PRs, issues, repos     | "Summarize recent changes in this repo" |

### 🧪 Exercise 4A — Ask @workspace about your code

In Copilot Chat, type:

```
@workspace What functions in this project are missing docstrings?
```

`@workspace` will index your files and answer based on actual code — not just the current file.

### 🧪 Exercise 4B — Use @vscode for settings help

```
@vscode How do I enable format-on-save for Python files?
```

This is dramatically better than Googling — `@vscode` knows your exact VS Code version and available settings.

### 🧪 Exercise 4C — Use @terminal to debug a command

Run a command that fails in the terminal (e.g., `python exercises/sample_code.py`), then in Copilot Chat type:

```
@terminal Why did that fail?
```

`@terminal` reads the actual terminal output to give a specific answer.

### 🔑 Key insight

Agents change **where Copilot looks** for context. Without an agent, Copilot only sees the current file. `@workspace` expands context to the whole repo. `@github` expands it to GitHub. Think of agents as choosing the right expert to ask.

---

## 5. � MCP Tools — Extending What the AI Can Do

**What they are:** Callable functions the AI invokes automatically mid-conversation via the **Model Context Protocol (MCP)** — an open JSON-RPC standard. The AI decides when to call them, passing structured arguments and receiving structured output.

**How they differ from Anthropic Agent Skills (Section 6):**

|                                      | MCP Tools                                                  | Anthropic Agent Skills                                                    |
| ------------------------------------ | ---------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Mechanism**                        | JSON-RPC function calls                                    | Filesystem — Claude reads files via `bash`                                |
| **What they encode**                 | What the AI can _do_ (call APIs, run commands, query data) | What the AI should _know_ (workflows, best practices, reference material) |
| **Content type**                     | Structured input → structured output                       | Markdown instructions + optional executable scripts                       |
| **Progressive disclosure**           | ❌ Full call each time                                     | ✅ 3 levels: metadata → instructions → resources                          |
| **Works in GitHub Copilot**          | ✅                                                         | ❌                                                                        |
| **Works in claude.ai / Claude Code** | ✅                                                         | ✅                                                                        |

> **Rule of thumb:** Use MCP Tools when you need the AI to _call something_. Use Agent Skills when you need the AI to _know something deeply_.

---

### 📊 The 4 Progressive Tiers

Skills and MCP tools exist on a spectrum from zero-effort to full-control. Start at Tier 1 and only go deeper when you need to.

```
Tier 1 ─── Built-in Skills        (zero config, already there)
Tier 2 ─── Pre-built MCP Servers  (no code — plug in a community/official server)
Tier 3 ─── FastMCP Custom Tools   (minimal code — decorator-based Python)
Tier 4 ─── Raw MCP Protocol       (full control — manual JSON-RPC)
```

---

### Tier 1 — Built-in Skills (zero effort)

These ship with Copilot. The AI chooses to invoke them automatically when it needs to. There is nothing to configure.

| Built-in skill           | What the AI can do with it                   |
| ------------------------ | -------------------------------------------- |
| **Read file**            | Open and read any file in your workspace     |
| **Search workspace**     | Find symbols, text, or files across the repo |
| **Run terminal command** | Execute shell commands and read output       |
| **Fetch URL**            | Retrieve content from a web page             |
| **GitHub search**        | Search code, issues, PRs (via `@github`)     |

### 🧪 Exercise 5A — Watch a built-in skill fire automatically

In Copilot Chat (no file selected), ask:

```
How many functions are defined across this entire workspace?
```

Watch the chat response — Copilot invokes the search skill automatically before answering. It didn't guess; it looked. You didn't ask it to search — it decided to.

---

### Tier 2 — Pre-built MCP Servers (no code)

The MCP ecosystem has hundreds of community and official servers you can plug in immediately. No Python required — just a JSON entry in `.vscode/mcp.json`.

**Where to find pre-built servers:**

- [github.com/modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) — official servers (filesystem, GitHub, Slack, databases, etc.)
- [mcp.so](https://mcp.so) — community directory

**Example:** The official fetch server adds a web-retrieval tool immediately:

```json
{
  "servers": {
    "fetch": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-fetch"]
    }
  }
}
```

### 🧪 Exercise 5B — Add a pre-built web-fetch MCP server

1. Add the snippet above to `.vscode/mcp.json`.
2. VS Code will prompt you to **Start** the server — click Start.
3. In Copilot Chat (agent mode), ask:

```
Fetch https://peps.python.org/pep-0008/ and summarize the key naming rules.
```

Copilot retrieves the actual page before summarizing. No code was written.

---

### Tier 3 — FastMCP: Custom Tools with Minimal Code

When no pre-built server covers your use case, write your own using **FastMCP** — a high-level library that reduces an MCP server to simple decorated functions.

Install: `pip install fastmcp`

See [`skills/fast_tool.py`](skills/fast_tool.py) — it exposes the same two tools as the Tier 4 server in ~40 lines instead of ~160:

```python
from fastmcp import FastMCP
mcp = FastMCP("my-tools")

@mcp.tool()
def validate_snake_case(names: list[str]) -> str:
    """Check whether each name follows snake_case convention."""
    import re
    pattern = re.compile(r"^[a-z][a-z0-9_]*$")
    return "\n".join(
        f"{'✅' if pattern.match(n) else '❌'} `{n}`" for n in names
    )

if __name__ == "__main__":
    mcp.run()
```

FastMCP infers the JSON schema from your **type hints** and **docstring** — no `TOOLS` dict, no protocol boilerplate.

### 🧪 Exercise 5C — Compare Tier 3 vs. Tier 4 side by side

Open both files:

- [`skills/fast_tool.py`](skills/fast_tool.py) — FastMCP (Tier 3, ~40 lines)
- [`skills/mcp_server.py`](skills/mcp_server.py) — Raw protocol (Tier 4, ~160 lines)

Both expose identical tools. Notice what FastMCP eliminates:

- The entire JSON-RPC dispatch loop
- The `initialize` / `tools/list` protocol handlers
- Manual `send()` / `recv()` I/O
- The hand-written `TOOLS` schema dict

Register `fast_tool.py` in `.vscode/mcp.json` under a second server name and confirm both work identically in chat.

> **Rule of thumb:** Use Tier 3 unless you need fine-grained protocol control (streaming, binary data, non-Python environments).

---

### Tier 4 — Raw MCP Protocol (full control)

The full JSON-RPC implementation. See [`skills/mcp_server.py`](skills/mcp_server.py).

Use this tier when you need to:

- Handle streaming tool responses
- Embed an MCP server inside a larger existing service
- Target a language where no high-level MCP library exists
- Implement advanced protocol capabilities (resources, subscriptions)

### 🧪 Exercise 5D — Add the same tool at both tiers

Add a `list_fixme_comments` tool to **both** [`skills/fast_tool.py`](skills/fast_tool.py) and [`skills/mcp_server.py`](skills/mcp_server.py).

For Tier 3 (FastMCP) — just add the decorated function:

```python
@mcp.tool()
def list_fixme_comments() -> str:
    """Scan all Python files for TODO or FIXME comments."""
    root = Path(__file__).parent.parent
    hits = []
    for py_file in root.rglob("*.py"):
        for i, line in enumerate(py_file.read_text().splitlines(), 1):
            if "TODO" in line or "FIXME" in line:
                hits.append(f"{py_file.relative_to(root)}:{i}  {line.strip()}")
    return "\n".join(hits) if hits else "No TODO/FIXME comments found."
```

For Tier 4 (raw MCP) — you also need to add an entry to `TOOLS` and a branch in `handle()`. The logic is the same; the ceremony is not.

---

### 🔑 Key Insights

**Skills ≠ MCP Tools:**

- **Skill** = a _capability_ (the what)
- **MCP Tool** = an _implementation_ (the how)
- Built-in skills are invisible — present with zero setup.
- MCP tools become skills the moment their server is registered.

**Which tier should I use?**

```
Need a new capability?
  └─ Does a pre-built MCP server exist?   → Tier 2 (no code)
  └─ No, but the logic is straightforward  → Tier 3 (FastMCP)
  └─ Need full protocol control            → Tier 4 (raw MCP)
```

**The layered model:**

```
Instructions  →  shape HOW the AI responds (style, language, conventions)
Agents        →  shape WHERE the AI looks for context
Skills        →  shape WHAT ACTIONS the AI can take
Prompts       →  shape WHAT TASK the AI performs
```

---

## 6. � Anthropic Agent Skills — Filesystem-Based Domain Expertise

> ⚠️ **Platform note:** Agent Skills are specific to **Anthropic's Claude ecosystem** — claude.ai, the Claude API, Claude Code, and the Claude Agent SDK. They are **not** available in GitHub Copilot. This section teaches the concept so you can apply it when working in Claude products.

**What they are:** Directories containing a `SKILL.md` file (plus optional scripts and resources) that give Claude deep, reusable domain expertise. Claude discovers and reads them via `bash` — like handing a new teammate an onboarding guide rather than calling an API.

---

### 🏗️ Anatomy of an Agent Skill

Every skill is a folder:

```
python-conventions/
├── SKILL.md          ← Required: YAML frontmatter + instructions
├── EXAMPLES.md       ← Optional: additional reference material
└── scripts/
    └── lint_check.py ← Optional: executable scripts Claude can run via bash
```

`SKILL.md` always starts with YAML frontmatter:

```yaml
---
name: python-conventions
description:
  Apply this workspace's Python coding standards when writing, reviewing,
  or refactoring Python code. Use when the user asks to write Python, review code
  quality, or check code against project standards.
---
```

> The `description` is critical — it tells Claude _when_ to activate the skill. Write it as "Use when..." to be explicit about the trigger.

---

### 📊 Progressive Disclosure: 3 Levels of Loading

Content is loaded _on demand_ — not all at once:

| Level                     | What loads                | When                              | Context cost                                                           |
| ------------------------- | ------------------------- | --------------------------------- | ---------------------------------------------------------------------- |
| **1 — Metadata**          | YAML frontmatter only     | Always, at startup                | ~100 tokens per skill                                                  |
| **2 — Instructions**      | Full `SKILL.md` body      | When description matches the task | < 5,000 tokens                                                         |
| **3 — Resources/scripts** | Bundled files and scripts | Only when referenced              | Near zero — scripts run via `bash`; only their _output_ enters context |

This means you can install many skills with almost no startup cost. Claude only "reads" a skill when it decides the task needs it.

---

### 🧪 Exercise 6A — Read the sample skill

Open [`skills/python-conventions/SKILL.md`](skills/python-conventions/SKILL.md) and notice:

- The `name` field: lowercase letters, numbers, and hyphens only (max 64 chars)
- The `description`: it states _when_ Claude should activate the skill, not just _what_ it does
- The body: the same rules already in `.github/copilot-instructions.md` — but packaged for on-demand loading

> **Key comparison:** `copilot-instructions.md` injects _all_ content into _every_ message (always-on, full cost every time). A Skill loads metadata at startup (~100 tokens) and full instructions only when triggered.

---

### 🧪 Exercise 6B — Compare a Skill to Instructions

Open both files side by side:

- [`.github/copilot-instructions.md`](.github/copilot-instructions.md)
- [`skills/python-conventions/SKILL.md`](skills/python-conventions/SKILL.md)

|                          | `copilot-instructions.md` | Agent Skill                           |
| ------------------------ | ------------------------- | ------------------------------------- |
| **Always active?**       | ✅ Every message          | ❌ Only when triggered                |
| **Context cost**         | All content, every time   | Progressive (Level 1 only at startup) |
| **Can include scripts?** | ❌                        | ✅                                    |
| **Works in Copilot?**    | ✅                        | ❌ (Claude ecosystem only)            |
| **Shareable via git?**   | ✅                        | ✅                                    |
| **Best for**             | Rules always enforced     | Deep expertise loaded on demand       |

---

### 🧪 Exercise 6C — Create your own skill

Create `skills/git-workflow/SKILL.md` that packages your team's Git conventions. Structure it with:

1. YAML frontmatter: `name: git-workflow`, `description: Use when the user asks about git, branching, committing, or creating PRs...`
2. Level 2 body: branch naming rules, commit message format, PR checklist
3. Level 3 reference: link to a `scripts/validate_branch_name.py` you write

Then compare the effort to adding the same rules to `copilot-instructions.md`.

---

### 🔑 Key Insights

**MCP Tools vs. Agent Skills — when to choose:**

| I need Claude to...                | Use         |
| ---------------------------------- | ----------- |
| Call an external API               | MCP Tool    |
| Run a shell command and get output | MCP Tool    |
| Follow a multi-step workflow       | Agent Skill |
| Reference bundled docs or schemas  | Agent Skill |
| Work in GitHub Copilot             | MCP Tool    |
| Work in claude.ai or Claude Code   | Either      |

---

## 7. 🔄 How They Work Together

Here's a real workflow combining all six features:

```
1. INSTRUCTIONS    →  "Always use Python, PEP 8, pytest"  (background, always on)
2. AGENT SKILL     →  python-conventions/ loaded when Claude detects a Python task (Claude ecosystem)
3. MCP TOOL        →  validate_snake_case called to check identifier names (Copilot + Claude Desktop)
4. AGENT           →  @workspace "Find all functions without error handling"
5. SLASH COMMAND   →  /fix  (quick one-off fix on a specific selection)
6. PROMPT          →  /add-tests  (enforce our team's exact test structure)
```

### The Decision Tree

```
Do you want it to apply automatically, always?
  └─ YES → Instructions

Do you want to ask about your whole codebase or a specific domain?
  └─ YES → Agent (@workspace, @vscode, @terminal, @github)

Do you need the AI to CALL something (API, shell, external system)?
  └─ YES → MCP Tool (.vscode/mcp.json — works in Copilot + Claude Desktop)

Do you need the AI to KNOW something deeply (workflow, domain expertise)?
  └─ YES → Agent Skill (SKILL.md directory — Claude ecosystem only)

Is it a built-in action (explain/fix/test/doc)?
  └─ YES → Slash Command (/explain, /fix, /tests, /doc)

Do you want a reusable, team-shareable custom command?
  └─ YES → Prompt (.prompt.md file)
```

---

## 📁 Workspace File Map

```
.github/
  copilot-instructions.md          ← Instructions (always active)
  prompts/
    add-tests.prompt.md            ← Custom prompt: generate tests
    add-docstrings.prompt.md       ← Custom prompt: add missing docs
    explain-function.prompt.md     ← Custom prompt: structured explanation

.vscode/
  mcp.json                         ← Registers MCP servers (Tier 2, 3, and 4 skills)

skills/
  fast_tool.py                     ← MCP Tier 3: custom tools via FastMCP (minimal code)
  mcp_server.py                    ← MCP Tier 4: custom tools via raw JSON-RPC (full control)
  python-conventions/
    SKILL.md                       ← Agent Skill: Python coding standards (Claude ecosystem only)

exercises/
  sample_code.py                   ← Code to practice on

README.md                          ← This file
```
