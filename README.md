![cpp-skills — C++ engineering workflows](cover.svg)

**Seven reusable workflows for C++ engineering with coding agents.** From designing a public interface to checking what still owns memory after the work is done.

[C++ style guide](docs/style.md) · [Try the memory example](#where-did-the-memory-go) · [Install](#use-in-a-project) · [Lessons learned](docs/lessons.md)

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

## Pick a workflow

| Skill | Question it answers |
|---|---|
| [cpp-code](skills/cpp-code/SKILL.md) | How should this change fit the surrounding C++? |
| [cpp-design](skills/cpp-design/SKILL.md) | Who owns the resource and what can callers rely on? |
| [cpp-memory](skills/cpp-memory/SKILL.md) | Is this a leak, retained capacity or a temporary peak? |
| [cpp-performance](skills/cpp-performance/SKILL.md) | Is the speedup repeatable with equivalent output? |
| [cpp-testing](skills/cpp-testing/SKILL.md) | Which small test catches the original failure? |
| [cpp-review](skills/cpp-review/SKILL.md) | What input or interleaving breaks this change? |
| [cpp-lessons](skills/cpp-lessons/SKILL.md) | What evidence should the next contributor have? |

## Use in a project

Run one of these commands from this collection. Replace `../your-project` with the project root. Choose one location per project to avoid duplicate discovery.

```sh
# Claude Code
python3 tools/install.py ../your-project/.claude/skills

# Codex
python3 tools/install.py ../your-project/.agents/skills

# GitHub Copilot
python3 tools/install.py ../your-project/.github/skills
```

Append skill names to install a subset, for example `cpp-memory cpp-lessons`. Add `--dry-run` to preview. The installer copies only SKILL.md files, skips identical copies and stops on conflicting edits. It uses no credentials or network calls.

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
