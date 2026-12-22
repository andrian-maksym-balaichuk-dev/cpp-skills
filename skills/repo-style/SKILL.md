---
name: repo-style
description: "Use before writing code in an unfamiliar repo or language: learn its conventions and follow them."
---

# Repo Style

Precedence: the user's request, then AGENTS.md or CONTRIBUTING, formatter and linter config, neighboring code in the same module, then the language's usual defaults (C++: `cpp-code`).

1. Read the rules files and tool configs.
2. Read two or three recently changed files near your change, and their tests. Old corners may not reflect current style.
3. Note naming, layout, error handling, logging, test harness, existing helpers and dependency policy.

Reuse what exists before adding a helper or dependency. Mixed styles: follow the file you edit. Never reformat or rename untouched code. Raise a harmful convention once; do not change it silently.
