---
name: cpp-performance
description: "Use when C++ is slow or must get faster: profiling, hot paths, cache and data layout, allocations, latency, build time."
effort: high
---

# C++ Performance

Get a baseline with `cpp-benchmark` before editing. Profile; do not guess.

1. Reduce work first: algorithm, complexity, items visited, processes started. Micro-optimization comes after.
2. Data layout and cache locality: contiguous storage, hot fields together, fewer indirections.
3. Hot paths: no needless allocation, copy, lock or formatting; choose dispatch outside the loop; make branches predictable.
4. State a mechanism and what would disprove it; verify with counters or allocation counts, not time alone.
5. Build time: measure first (Clang `-ftime-trace`), then cut heavy headers, use PCH or ccache.
6. Check memory, tail latency and a pathological input.

Keep a change only if it beats noise with identical outputs; otherwise revert.
