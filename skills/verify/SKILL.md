---
name: verify
description: "Use before reporting a code or build change as done: run build, tests, sanitizers, lint and format checks."
---

# Verify

Take commands from CLAUDE.md/AGENTS.md, then CI, then the build files (C++: `cpp-build` lists them). Never assume a build system.

1. Configure and build with warnings as the project sets them.
2. Run the tests; zero tests run is a failure.
3. Sanitizer, lint and coverage configurations the project has.
4. The repo's formatter on changed files, only if it configures one.
5. Packaging change: build the package.

Keep logs out of context: `cmd >/tmp/step.log 2>&1 || { grep -nm20 -iE 'error|fail' /tmp/step.log; tail -n 20 /tmp/step.log; false; }`. Open more only if that does not explain it.

Skip what the project lacks and say so. Report every failure and skipped step. Compiled is not tested.
