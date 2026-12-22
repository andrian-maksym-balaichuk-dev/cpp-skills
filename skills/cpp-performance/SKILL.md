---
name: cpp-performance
description: "Use when C++ is slow or must get faster: latency or throughput regressions, hot paths, cache effects, build time, benchmarks."
effort: high
---

# C++ Performance

Define the user-visible metric and a correctness oracle first. Record compiler, flags, CPU, OS, revision, input seed and cache state. Keep cold/warm and input sizes separate.

1. Reproduce in Release with symbols. Profile before editing. Separate amount of work (items visited, processes started) from cost per item. Keep setup, I/O and teardown out of the timed region unless they are the metric.
2. State a mechanism and what would disprove it. Verify it directly (allocation counts, counters), not only by time.
3. Fixed inputs, `steady_clock` or the project harness, consume outputs, warm up, interleave baseline and candidate over several rounds. Keep raw samples; report median, spread, count, units. A difference within noise is inconclusive.
4. Prove outputs are equivalent for every workload, against a simple reference when possible.
5. Check memory, tail latency and a pathological input. Report regressions even if the average improves.

Return the command, environment, per-case results, correctness evidence and keep or revert. One machine does not prove a general speedup. No timing thresholds on shared CI.
