---
name: task-plan
description: "Use before a large or unclear task or a new app or feature idea: scope, smallest useful version, steps and a check for done."
effort: high
---

# Task Plan

Skip for a change you can describe in one sentence.

New app or feature: first name who has the problem, one core flow, the smallest version that proves it, what data is stored and the riskiest assumption. Do not invent market facts.

1. Read the code, tests and project rules before asking anything.
2. Restate the goal and who it is for. Name what is out of scope.
3. Ask only what changes the design and cannot be found in the repo; state other assumptions.
4. List the files and callers touched, data or compatibility at risk, and the riskiest unknown. Try that unknown first.
5. Deliver a thin end-to-end slice first, then widen. Order small steps that each build and pass, each with the command or observation that proves it.
6. Define done: behavior, tests, docs.

Keep it to a screen. When the facts change, change the plan and say why.
