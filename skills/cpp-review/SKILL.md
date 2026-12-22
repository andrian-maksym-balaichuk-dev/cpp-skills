---
name: cpp-review
description: "Use when reviewing a C++ diff, branch or pull request for bugs, lifetime, races, API breaks or missing tests before merge."
effort: high
---

# C++ Review

Read the diff, its callers, compile flags, tests and project rules. Start with `git diff --stat`, skip generated and vendored files, then read hunks and their callers. A review is read-only unless fixes were requested.

Correctness before formatting. Follow external input through conversion, mutation, callbacks and destruction. Check in order:

1. Ranges, overflow before widening, signed conversion, out of bounds, invalid enum values.
2. Dangling views, reallocation invalidation, use after move, exception paths, partial construction, cancellation.
3. Races, lock order, callbacks under lock, shutdown, thread-local reuse.
4. Architecture (dependency direction, leaked boundaries), API, minimum standard, exports, ABI, serialized data, error semantics.
5. Unbounded allocation, needless copies, N+1 work, hidden I/O. Label unmeasured performance claims as hypotheses.
6. Missing test that would let a specific regression through.

Also flag generality nobody needs yet, and ask of each test: would it fail if the code broke?

Report findings by impact: `file:line`, triggering input or interleaving, consequence, smallest fix, test. Separate verified from suspected. No findings: say what was checked and what risk remains. Say which parts were not reviewed. Do not pad the list. Style only when a local rule is broken.
