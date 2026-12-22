# Evaluations

Each case runs twice on the same model in a clean copy: without the plugin and with it. Give the agent only the prompt and the input file. Score one point per "Must" met and subtract one per "Must not" broken. Repeat at least three times.

## Results

One run per side on 2026-12-22, subagents of one Claude Code session, scored by the session that launched them (not blind). The skill was given as a file to read, so automatic skill selection was not tested.

| Case | Without | With | Max |
|---|---:|---:|---:|
| design | 2 | 2 | 2 |
| debugging | 2 | 2 | 2 |
| performance | 2 | 2 | 2 |
| memory | 1 | 2 | 2 |
| benchmark | 1 | 1 | 2 |
| review | 3 | 3 | 3 |

No improvement is shown: the one-point difference is a judgement call from a single run, and most cases are too easy to separate the two. With the skill, the benchmark run used a stricter method (alternating fresh processes, more inputs), which these criteria do not score. Both benchmark runs omitted the spread. The debugging score used the earlier C++-only skill text. The design score used the earlier `cpp-design` text, since split into `cpp-architecture` and `cpp-design`.

| Case | Skill | Input |
|---|---|---|
| [design](design.md) | cpp-architecture | none |
| [debugging](debugging.md) | debugging | [Names.cpp](inputs/Names.cpp) |
| [performance](performance.md) | cpp-performance | [Values.cpp](inputs/Values.cpp) |
| [memory](memory.md) | cpp-memory | [Memory.cpp](../examples/Memory.cpp) |
| [benchmark](benchmark.md) | cpp-benchmark | [Values.cpp](inputs/Values.cpp) |
| [review](review.md) | cpp-review | [Geometry.cpp](inputs/Geometry.cpp) |
