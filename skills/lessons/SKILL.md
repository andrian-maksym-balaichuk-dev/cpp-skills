---
name: lessons
description: "Use after a confirmed bug, benchmark surprise or user correction, or when asked to remember a repository convention."
---

# Lessons

Lessons live in `LESSONS.md` in the repo's own lessons skill folder: `skills/lessons/` if the repo ships skills, else `.claude/skills/lessons/` or `.agents/skills/lessons/`, never the installed plugin's folder. Keep it local: add it to `.git/info/exclude` (or `.gitignore`); never commit or push it.

Before related work, check AGENTS.md and that file by component and symptom. Verify a lesson against current code; newer evidence wins.

Record only confirmed, durable lessons, when file edits are in scope; otherwise propose the entry.

- Title and scope: component, versions, conditions.
- Symptom: concrete failure or measurement.
- Cause: supported by evidence.
- Change: smallest fix and trade-off.
- Guard: test name or command and expected result.
- Revisit: when this stops being true.

Merge duplicates, correct stale entries, prefer a regression test over prose. No secrets, customer data, private code or internal paths. Never copy a private lesson into a public repo.
