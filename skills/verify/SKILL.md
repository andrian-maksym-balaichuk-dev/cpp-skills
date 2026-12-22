---
name: verify
description: "Use before reporting a code or build change as done: run build, tests, sanitizers, lint and format checks."
effort: low
---

# Verify

Take commands from AGENTS.md, then CI, then the build files (`cpp-build` lists them). Never assume CMake or a preset name.

1. Configure and build with warnings as the project sets them.
2. Run the tests; zero tests run is a failure.
3. Sanitizer, lint and coverage configurations the project has.
4. Format check on changed files, only if the repo has a `.clang-format` or its own format command.
5. Packaging change: build the package.

Skip what the project lacks and say so. Report every failure and skipped step. Compiled is not tested.
