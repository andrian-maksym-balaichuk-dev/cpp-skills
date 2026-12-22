# Evaluations

Each case runs twice on the same model in a clean copy: without the plugin and with it. Give the agent only the prompt and the input file. Score one point per "Must" met and subtract one per "Must not" broken. Repeat at least three times.

No comparison has been run yet, so no improvement is claimed.

| Case | Skill | Input |
|---|---|---|
| [design](design.md) | cpp-design | none |
| [debugging](debugging.md) | cpp-debugging | [Dangling.cpp](inputs/Dangling.cpp) |
| [performance](performance.md) | cpp-performance | [Slow.cpp](inputs/Slow.cpp) |
| [memory](memory.md) | cpp-memory | [Memory.cpp](../examples/Memory.cpp) |
| [benchmark](benchmark.md) | cpp-benchmark | [Slow.cpp](inputs/Slow.cpp) |
| [review](review.md) | cpp-review | [Overflow.cpp](inputs/Overflow.cpp) |
