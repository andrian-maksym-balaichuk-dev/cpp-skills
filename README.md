![cpp-skills — C++ engineering workflows](cover.svg)

**Production-grade C++ engineering skills for performance-critical, cross-platform systems, plus git workflows, as one plugin for Claude Code, Codex and GitHub Copilot.** House style and style checks, design, review, memory, performance, testing, build and history search.

[C++ style guide](docs/style.md) · [Contributing](AGENTS.md) · [Try the memory example](#where-did-the-memory-go) · [Install](#install) · [Lessons learned](docs/lessons.md)

## Where did the memory go?

A vector is empty. Why does it still own half a megabyte?

[Memory.cpp](examples/Memory.cpp) tracks requests to one C++ memory resource while a vector grows to 100,000 integers. Run it with Python 3 and a C++20 compiler on Linux or macOS.

```sh
python3 tools/check.py
```

One Linux run with GCC 14.2 and libstdc++ produced these numbers.

| Strategy | Allocations | Peak bytes | After clear | After destruction |
|---|---:|---:|---:|---:|
| Grow as needed | 18 | 786,432 | 524,288 | 0 |
| Reserve once | 1 | 400,000 | 400,000 | 0 |

The old and new buffers briefly coexist during growth. Clearing the vector keeps capacity available. These counts cover the vector's requested storage only. Process RSS, allocator overhead and growth factors can differ.

## Skills

| Skill | Question it answers |
|---|---|
| [cpp-code](skills/cpp-code/SKILL.md) | How should this change fit the house style and surrounding C++? |
| [cpp-architecture](skills/cpp-architecture/SKILL.md) | Where does this belong and which way do dependencies point? |
| [cpp-design](skills/cpp-design/SKILL.md) | Does this need a new type, and how should it split? |
| [cpp-review](skills/cpp-review/SKILL.md) | What input or interleaving breaks this change? |
| [cpp-debugging](skills/cpp-debugging/SKILL.md) | What is the actual cause? |
| [cpp-concurrency](skills/cpp-concurrency/SKILL.md) | Who shares this state and how does it shut down? |
| [cpp-security](skills/cpp-security/SKILL.md) | What can hostile input do? |
| [cpp-api](skills/cpp-api/SKILL.md) | Which consumer does this change break? |
| [cpp-refactoring](skills/cpp-refactoring/SKILL.md) | Does it still behave the same? |
| [cpp-algorithms](skills/cpp-algorithms/SKILL.md) | Which structure fits the real input size? |
| [cpp-portability](skills/cpp-portability/SKILL.md) | Why does it differ on another platform? |
| [cpp-testing](skills/cpp-testing/SKILL.md) | Which small test catches the original failure? |
| [cpp-build](skills/cpp-build/SKILL.md) | Why does it not configure, compile or link? |
| [cpp-memory](skills/cpp-memory/SKILL.md) | Is this a leak, retained capacity or a temporary peak? |
| [cpp-performance](skills/cpp-performance/SKILL.md) | Where does the time go? |
| [cpp-benchmark](skills/cpp-benchmark/SKILL.md) | Is the difference real or noise? |
| [cpp-lessons](skills/cpp-lessons/SKILL.md) | What evidence should the next contributor have? |
| [code-comments](skills/code-comments/SKILL.md) | Does this comment say something the code cannot? |
| [task-plan](skills/task-plan/SKILL.md) | What exactly is being built, and how is done checked? |
| [ci-fix](skills/ci-fix/SKILL.md) | Why does it fail only in CI? |
| [release](skills/release/SKILL.md) | What changed, which version, and is the package usable? |
| [write-docs](skills/write-docs/SKILL.md) | Can the reader do the task from this page? |
| [verify](skills/verify/SKILL.md) | Did build, tests, sanitizers and format actually pass? |
| [git-branch](skills/git-branch/SKILL.md) | How do I branch, switch, stash, sync or open a PR safely? |
| [git-commit](skills/git-commit/SKILL.md) | What goes in this commit and how is it described? |
| [git-search](skills/git-search/SKILL.md) | Where is it used, and which commit changed it? |

Skills stay small: only the description is listed until a skill is used. `effort` hints (low for git and checks, high for planning, architecture, design, debugging, review, memory, performance, benchmark, concurrency, security and API) are read by Claude Code. Codex and Copilot are expected to ignore them (not verified) and use the model and effort you pick. No model is pinned.

[cpp-code/assets](skills/cpp-code/assets/) holds the `.clang-format`, `.clang-tidy` and `.editorconfig` the style refers to.

## Install

The plugin commands below follow each tool's documented layout but have **not yet been run** against the tools. Manifests are checked statically by `tools/check.py`.

```sh
# Claude Code
/plugin marketplace add andrian-maksym-balaichuk-dev/cpp-skills
/plugin install cpp-skills@cpp-skills

# Codex
codex plugin marketplace add andrian-maksym-balaichuk-dev/cpp-skills
codex plugin add cpp-skills@cpp-skills

# GitHub Copilot CLI
copilot plugin marketplace add andrian-maksym-balaichuk-dev/cpp-skills
copilot plugin install cpp-skills@cpp-skills
```

### Copy into one project instead

Run from this repository. Use `.claude/skills` (Claude Code), `.agents/skills` (Codex) or `.github/skills` (Copilot).

```sh
python3 tools/install.py ../your-project/.claude/skills
```

Append names to install a subset. Add `--dry-run` to preview. The installer skips identical files and stops on conflicting edits.

A project that already has its own `cpp-code`, `git-commit` or similar in `.claude/skills` will load both once the plugin is installed. Remove the local copies when you migrate it.

## References

[C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) ·
[Google Benchmark](https://github.com/google/benchmark) ·
[GoogleTest](https://github.com/google/googletest) ·
[Clang-Tidy](https://clang.llvm.org/extra/clang-tidy/) ·
[OpenSSF hardening](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html) ·
[Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/) ·
[YAGNI](https://martinfowler.com/bliki/Yagni.html) ·
[The wrong abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction) ·
[Decision records](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html) ·
[KDE ABI rules](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) ·
[Google review practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ·
[CMake presets](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html) ·
[git bisect](https://git-scm.com/docs/git-bisect)

[Evaluation cases](evaluations/) compare an agent with and without the skills.

## Commit messages

Use an imperative subject and a short explanation when useful. Preserve human attribution. Omit automated signatures and generated credits. Run this optional check on a proposed message or the most recent commit.

```sh
python3 tools/check_commit.py path/to/message.txt
git log -1 --format=%B | python3 tools/check_commit.py
```

The check reports violations without editing messages or changing Git configuration.

Try this prompt with the example in this repository after installing the skills.

> Use $cpp-memory to investigate examples/Memory.cpp. Explain why live bytes stay high after clear(). Run both strategies and identify what the measurement misses. Use $cpp-lessons to propose a regression guard.

## Conventions

These defaults come from [anpcx](https://github.com/andrian-maksym-balaichuk-dev/anpcx) and [cpp-cmake-conan](https://github.com/andrian-maksym-balaichuk-dev/cpp-cmake-conan). Local conventions take precedence. Keep an existing library's minimum C++ standard, API and build layout intact.

Skills are Markdown instructions. They do not run in the background. The project keeps its own lessons in version-controlled documentation.
