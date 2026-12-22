---
name: refactoring
description: "Use when restructuring or modernizing code without changing behavior: splitting, renaming, legacy cleanup."
---

# Refactoring

1. State the goal and what must not change: behavior, API, data formats, performance.
2. No tests: add characterization tests that pin current behavior, odd cases included.
3. Small steps that each build and pass. Commit mechanical edits (rename, move, format) apart from logic changes.
4. Introduce a seam before replacing a dependency. Keep old and new side by side only while migrating callers.
5. Let tools do mechanical edits (IDE or language-server rename, codemod, formatter, a short script), then review `git diff --stat` and samples. Do not retype files.
6. Grep every caller, including generated code, reflection, config, other targets and bindings.

A bug found on the way is reported or fixed separately. Stop when the goal is met.

## C++
- Also keep the ABI. Modernize one idiom at a time: `clang-tidy --export-fixes=fixes.yaml` on chosen checks, review, then `-fix`. Tighten warnings one flag at a time from a recorded baseline.
- `auto`, views and moves can change lifetime or copies. Search macros and templates too.
