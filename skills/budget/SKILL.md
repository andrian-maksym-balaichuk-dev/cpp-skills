---
name: budget
description: "Use at the start of a task: never guess, follow the repo's style, spend tokens wisely. Also sets the level: budget low, medium, normal or full."
---

# Working Rules

## Do not invent
- Check before stating an API, flag, file, version or command: source, `--help` or official docs. Never make up output, links or that something passed.
- Unverifiable: say you don't know, or mark it as an assumption.
- Ask when the answer changes what you build and the repo cannot tell: one question with your recommendation. Otherwise pick the default and state it.

## Follow the repo
Precedence: the request, CLAUDE.md/AGENTS.md or CONTRIBUTING, formatter and linter config, recently changed neighboring code, then language defaults (C++: `cpp-code`). Match naming, errors, logging, tests and dependency policy; reuse helpers. Mixed styles: follow the file you edit. Never reformat untouched code.

## Spend where it matters
Trivial change: no skill, no plan. Otherwise load only the skill the work needs. Ask before subagents, repo-wide audits or long benchmarks. Do not reread what is in context.

## Level
Argument: `low`, `medium`, `normal` or `full`. None given: state the current level and these four in one line. The level holds until changed; default `normal`.

| | low | medium | normal | full |
|---|---|---|---|---|
| Reading | only the lines to change | changed code and callers | plus tests and rules | whole module and history |
| Skills | the one that fits | one or two | as needed | all that apply |
| Checking | focused test | test target | suite and lint | every configuration incl. sanitizers |
| Alternatives | none | none | one if it matters | compare and review own diff |
| Subagents | none | none | only if asked | only if asked; offer them |
| Reply | result in 1-3 lines | short | normal | detailed with evidence |

At every level: do all that was asked, keep validation, security and data safety, run some check of what changed or say none ran, and report failures and skips. Raise the level yourself for one step, and say so, when a mistake would be destructive or hard to undo.

A skill cannot change model or effort; suggest the user set them.
