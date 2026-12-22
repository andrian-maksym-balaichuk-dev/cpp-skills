---
name: cpp-refactoring
description: "Use when modernizing or restructuring legacy C++ without changing behavior: splitting classes, removing raw new, upgrading idioms."
---

# C++ Refactoring

1. State the goal and what must not change: behavior, API, ABI, formats, performance.
2. No tests: add characterization tests that pin current behavior, odd cases included.
3. Small steps that each build and pass. Commit mechanical edits (rename, move, format) apart from logic changes.
4. Introduce a seam before replacing a dependency. Keep old and new side by side only while migrating callers.
5. Modernize one idiom at a time: `clang-tidy --export-fixes=fixes.yaml` on chosen checks to review before `-fix`. Tighten warnings one flag at a time from a recorded baseline. `auto`, views and moves can change lifetime or copies.
6. Grep every caller, including macros, templates, other targets and bindings.

A bug found on the way is reported or fixed separately. Stop when the goal is met.
