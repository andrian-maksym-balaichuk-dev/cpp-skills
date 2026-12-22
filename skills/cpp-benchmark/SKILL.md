---
name: cpp-benchmark
description: "Use to measure or compare C++ speed: A/B runs, baselines, Google Benchmark or custom harness, noise, percentiles, proving a speedup."
effort: high
---

# C++ Benchmark

1. Define the user-visible metric and a correctness oracle. Freeze the baseline revision and inputs.
2. Record compiler, flags, CPU, OS, revision, seed and cache state. Keep cold/warm and input sizes separate.
3. Release build with symbols. `steady_clock` or the project harness, consume outputs, warm up. Keep setup, I/O and teardown outside the timed region unless they are the metric.
4. Alternate baseline and candidate (ABBA) over several rounds in fresh processes. Keep raw samples.
   Google Benchmark: `--benchmark_repetitions=10 --benchmark_enable_random_interleaving=true`; compare with `tools/compare.py benchmarks old new` (its U test needs 9+ repetitions). Store a result in a local, then `DoNotOptimize` it. `UseRealTime()` for threaded code.
5. Every result states median, spread (IQR or min-max), sample count and units; add percentiles when latency matters. A difference within noise is inconclusive: reject the change.
6. Prove equal outputs on every workload, against a simple reference when possible. Include a pathological input.

Return the command, environment, per-case results and keep or revert. Report regressions even if the average improves. One machine proves nothing general. No timing thresholds on shared CI.
