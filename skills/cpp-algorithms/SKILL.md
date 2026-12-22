---
name: cpp-algorithms
description: "Use when choosing or implementing an algorithm or data structure: complexity, graph search, routing, containers, large inputs."
---

# C++ Algorithms

1. Get real sizes, value ranges, update/query ratio, latency and memory budget, and whether results must be exact or deterministic.
2. Check the standard library and existing project code first.
3. Compare candidates by time, space and worst case at the real size. Small `n`: a `vector` and linear scan often wins.
4. Default containers: `vector`, sorted `vector`, `unordered_map` with `reserve`. Node containers only for stable addresses or frequent splicing.
5. Guard overflow in weights and indices; define tie-breaking, empty, disconnected and duplicate cases.
6. Test against a brute-force reference on random seeded inputs.

State invariants and complexity in the answer. Speed claims go through `cpp-benchmark`.
