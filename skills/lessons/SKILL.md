---
name: lessons
description: "Use after a confirmed bug or user correction, to remember a repo convention, or to hand work to a new session when context runs out."
---

# Notes

Lessons live in `LESSONS.md` in the repo's own lessons skill folder: `skills/lessons/` if the repo ships skills, else `.claude/skills/lessons/` or `.agents/skills/lessons/`, never the installed plugin's folder. Keep it local: add it to `.git/info/exclude` (or `.gitignore`); never commit or push it.

Before related work, check CLAUDE.md/AGENTS.md and that file by component and symptom. Verify a lesson against current code; newer evidence wins.

Record only confirmed, durable lessons, when file edits are in scope; otherwise propose the entry.

- Title and scope: component, versions, conditions.
- Symptom: concrete failure or measurement.
- Cause: supported by evidence.
- Change: smallest fix and trade-off.
- Guard: test name or command and expected result.
- Revisit: when this stops being true.

Merge duplicates, correct stale entries, prefer a regression test over prose. No secrets, customer data, private code or internal paths. Never copy a private lesson into a public repo.

## Handoff
Write a short note the next reader can act on without this chat. Local file, not committed, unless asked.

- Goal and constraints, including what the user asked for and ruled out.
- Done, with proof: commits, commands, results.
- Current state: branch, uncommitted files, running processes.
- Next step, then open questions and risks.
- Tried and failed, so it is not repeated.

Point to files and commits instead of copying them. Separate verified from assumed. No secrets.
