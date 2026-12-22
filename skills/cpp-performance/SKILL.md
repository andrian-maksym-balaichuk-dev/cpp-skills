---
name: cpp-performance
description: "Benchmark and optimize C++ hot paths reproducibly. Use for latency regressions, graph search, cache effects, build times or throughput."
---

# C++ Performance

Define the user-visible metric and a correctness oracle first. Record compiler, flags, CPU, OS, revision, input seed and cache state. Keep different providers, input sizes and cold versus warm paths separate.

1. Reproduce in Release with comparable symbols and diagnostics. Profile before editing. Distinguish algorithmic work (edges visited, processes started) from cost per operation. Separate I/O, setup and teardown from the timed loop unless they belong to the requested metric.
2. Propose a mechanism and a falsifier. Example: reserving the final capacity should remove growth allocations. Verify with allocation counts and peak memory. A smaller time alone does not establish the cause.
3. Precompute deterministic inputs. Use steady_clock or the local harness. Batch short operations, consume outputs and inspect optimized code if elimination is plausible. Warm up separately. Interleave baseline and candidate in balanced order across independent rounds. Keep raw samples and report median, dispersion, sample count and units. Treat differences within noise as inconclusive.
4. Check equivalence on each workload. For routing compare reachability, legal turns, vehicle limits, endpoint validity and cost against a small reference solver. Equal-cost alternatives may legitimately differ in geometry. For build tools compare artifacts and actual subprocesses.
5. Check memory cost and tail cases. Run a small input and a pathological case. Report regressions separately even when aggregate time improves. Never claim a general speedup from one machine.

Return a reproducible command, environment, per-case results, correctness evidence and a keep/revert decision. Skip timing thresholds in shared CI unless the project has a controlled runner.

