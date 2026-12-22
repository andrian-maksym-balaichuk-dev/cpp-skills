---
name: explain-code
description: "Use when asked how a codebase, feature or programming concept works: entry points, data flow, explanation."
---

# Explain Code

1. Find the entry points (build files, `main`, routes, handlers) and follow one real request or action end to end, searching first and reading only the ranges on that path.
2. Explain purpose first, then the path: component, what it receives, what it changes, `file:line`.
3. For a concept, define it in two sentences, show where this repo uses it, then a minimal example.
4. Say what you verified by reading or running, and what you inferred. Code wins over stale docs; point out the difference.

Match the reader's level. A small diagram only when the flow branches. Read-only.
