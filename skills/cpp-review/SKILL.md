---
name: cpp-review
description: "Review C++ diffs for correctness and operational risk. Use for pull requests, pre-merge audits and evidence-based verification."
---

# C++ Review

Read the diff and relevant callers, target flags, tests, ownership declarations and project instructions. Stay read-only for a review request. For an implementation task, fix confirmed issues within scope and rerun checks.

Follow execution from external input through conversion, mutation, callbacks and destruction. Check these failure modes in order:

1. Invalid ranges, overflow before widening, signed conversions, out-of-bounds accesses and invalid enum values.
2. Borrowed objects surviving owners, vector reallocation, moved-from states, exception paths, cancellation and partial initialization.
3. Locks around callbacks, deadlock ordering, races, worker shutdown, thread-local reuse and publication of results.
4. Changed API, minimum standard, exported targets, binary layout, serialized data and error semantics.
5. Unbounded allocations, copied buffers, N+1 operations and hidden I/O. Label performance hypotheses until measured.
6. Missing tests that permit a specific regression. Apply formatting feedback only when tied to local rules.

Lead with findings ordered by impact. For each provide file and line, triggering input or interleaving, observable consequence, smallest fix and a regression test. Distinguish verified failures from hypotheses. If no findings remain, state what was checked and residual risk. Avoid manufacturing issues to fill a list.

