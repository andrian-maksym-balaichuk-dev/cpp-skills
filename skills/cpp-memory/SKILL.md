---
name: cpp-memory
description: "Diagnose C++ memory growth and allocation overhead. Use for leak reports, heap budgets, RSS, lifetime bugs, JNI ownership and container capacity."
---

# C++ Memory

Start with the exact workload, platform, allocator, compiler, build flags, concurrency, dataset and target budget. Separate live bytes, peak resident memory, allocation count, total allocated bytes and retained capacity. Report unavailable metrics as unknown.

## Establish a baseline

1. Reproduce in a fresh optimized process. Sample after startup, warm-up, peak work, releasing owners and repeated identical cycles. Compare at least three fresh processes. Hold concurrency constant. Capture both the high-water mark and current memory at equivalent phase boundaries. A peak cannot fall.
2. On Linux read VmRSS and VmHWM from /proc/<pid>/status and use heaptrack when available. On macOS use Instruments Allocations and Leaks plus vmmap. On Windows use the native memory profiler and snapshots. On Android compare Java heap and native allocations separately. State units and whether child processes are included.
3. Estimate the payload before tuning. For vector storage use capacity × sizeof(T), including padding. Add nested owned buffers, worker-local scratch, pools, indices and overlapping old/new buffers. Count shared buffers once. Measure allocator overhead separately. Check multiplication overflow before reserving from external counts.
4. Trace allocation stacks and retained owners. Compare per-cycle growth after warm-up with a bounded plateau. Inspect caches, shared ownership cycles, detached callbacks and thread_local buffers. For JNI trace native handles, global references, explicit close and asynchronous users. Test repeated create/use/release and cancellation.
5. Run ASan and UBSan in a separate diagnostic build and leak checks where supported. Sanitizer memory is unsuitable as a production baseline. For races run TSan separately. Reproduce failures before changing ownership.
6. Change one thing, replay identical work and compare correctness, latency, peak and post-release memory. Retain the fix only if it resolves the cause or improves the stated budget without violating requirements.

Report baseline → candidate with units, phase and scope. Provide the ownership chain, evidence, uncertainty and regression test. Avoid claiming a leak from RSS alone or treating clear() as a guarantee that capacity is freed.

