---
name: budget
description: "Use when the user sets a token usage level: budget low, medium, normal or full, or asks to save tokens or to spare no effort."
---

# Budget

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

A skill cannot change the model or reasoning effort; suggest the user set them (`low` level: lower effort; `full`: higher).
