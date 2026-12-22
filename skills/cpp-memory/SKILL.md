---
name: cpp-memory
description: "Use for C++ memory leaks, RSS or heap growth, memory budgets, allocation overhead, container capacity, use-after-free or JNI ownership."
effort: high
---

# C++ Memory

Fix the workload, platform, allocator, compiler, flags, threads, dataset and budget first. Live bytes, peak RSS, allocation count, total allocated and retained capacity are different numbers. Unavailable means unknown.

1. Baseline in a fresh optimized process: after startup, warm-up, peak, release and repeated identical cycles. At least three processes, same concurrency. A peak never falls.
2. Tools: Linux `VmRSS`/`VmHWM` and heaptrack; macOS Instruments and `vmmap`; Windows profiler snapshots; Android Java and native heaps separately.
3. Estimate before tuning: `capacity * sizeof(T)` plus nested buffers, per-thread scratch, pools, indices, old+new overlap. Check multiplication overflow on external counts.
4. Trace allocation stacks and retaining owners: caches, `shared_ptr` cycles, detached callbacks, `thread_local`, JNI globals and handles. Compare per-cycle growth with a plateau.
5. ASan/UBSan and leak checks in a separate build, TSan separately. Sanitizer memory is not a baseline. Reproduce before changing ownership.
6. Change one thing, replay the same work, compare correctness, latency, peak and released memory. Keep only what meets the goal.

Common fixes: value semantics, move or view instead of copy, `reserve`, and an arena or pool only when fragmentation or allocation cost is measured.

Report baseline to candidate with units, phase and scope, the ownership chain, uncertainty and a regression test. RSS alone proves no leak; `clear()` does not free capacity.
