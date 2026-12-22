---
name: cpp-performance
description: "Use when C++ is slow or must get faster: profiling, hot paths, cache and data layout, allocations, latency, build time, A/B benchmarks and proving a speedup."
effort: high
---

# C++ Performance

Measure a baseline (below) before editing. Profile; do not guess.

1. Reduce work first: algorithm, complexity, items visited, processes started. Micro-optimization comes after.
2. Data layout and cache locality: contiguous storage, hot fields together, fewer indirections.
3. Hot paths: no needless allocation, copy, lock or formatting; choose dispatch outside the loop; make branches predictable.
4. State a mechanism and what would disprove it; verify with counters or allocation counts, not time alone.
5. Build time: measure first (Clang `-ftime-trace`), then cut heavy headers, use PCH or ccache.
6. Check memory, tail latency and a pathological input.

Keep a change only if it beats noise with identical outputs; otherwise revert.

## Measuring
1. Define the user-visible metric and a correctness oracle. Freeze the baseline revision and inputs.
2. Record compiler, flags, CPU, OS, revision, seed and cache state. Keep cold/warm and input sizes separate.
3. Release build with symbols. `steady_clock` or the project harness, consume outputs, warm up. Keep setup, I/O and teardown outside the timed region unless they are the metric.
4. Alternate baseline and candidate (ABBA) over several rounds in fresh processes. Keep raw samples.
   Google Benchmark: `--benchmark_repetitions=10 --benchmark_enable_random_interleaving=true`; compare with `tools/compare.py benchmarks old new` (its U test needs 9+ repetitions). Store a result in a local, then `DoNotOptimize` it. `UseRealTime()` for threaded code.
5. Every result states median, spread (IQR or min-max), sample count and units; add percentiles when latency matters. A difference within noise is inconclusive: reject the change.
6. Prove equal outputs on every workload, against a simple reference when possible. Include a pathological input.

Return the command, environment, per-case results and keep or revert. Report regressions even if the average improves. One machine proves nothing general. No timing thresholds on shared CI.
