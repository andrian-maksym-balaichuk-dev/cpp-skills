---
name: cpp-lessons
description: "Capture and reuse project-specific C++ engineering lessons. Use after confirmed bugs, benchmark surprises, user corrections or a request to remember repository conventions."
---

# C++ Lessons Learned

At the start of relevant work, read the nearest AGENTS.md and matching entries in docs/lessons.md or the existing project knowledge log. Search by component, symptom and invariant. Verify a lesson against current code before applying it. New instructions and measured evidence supersede older advice.

After a confirmed issue, record a small durable lesson when documentation edits are in scope. Otherwise provide a proposed entry in the response. Keep it in the target repository. Never copy a private project lesson into a public collection. Exclude secrets, customer data, personal details, internal paths, private code and unapproved metrics.

## Entry format

- Title and scope — component, applicable versions or conditions.
- Symptom — concrete failing behavior or measurement.
- Cause — mechanism supported by evidence. Keep unconfirmed theories out.
- Change — the smallest correction and its trade-off.
- Guard — test name or reproducible command with expected result.
- Revisit — condition under which the advice expires.

Merge duplicates and correct stale claims. Prefer an executable regression test to another paragraph. Promote repeated, cross-cutting lessons into project instructions only with evidence and permission for that change. Do not write a diary of routine edits or silently alter global assistant memory.

Example: A first-failure counter reported fewer low bridges after closure checks moved earlier. Both rules matched the same roads. Test both rule orders and assert identical acceptance alongside different rejection distributions. This lesson expires if the policy changes to count every matching rule.

