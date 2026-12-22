# Lessons

Confirmed in this repository, in the [cpp-lessons](../skills/cpp-lessons/SKILL.md) format.

## A cleared vector still owns storage

- **Scope:** growing `std::pmr::vector<int>`, C++20; measured with GCC 14.2 and libstdc++ on Linux.
- **Symptom:** after 100,000 pushes and `clear()`, 524,288 requested bytes stay live.
- **Cause:** `clear()` keeps capacity; old and new buffers overlap during growth.
- **Change:** reserve once when the size is known. Reserving an untrusted upper bound can raise the peak.
- **Guard:** `python3 tools/check.py` checks bytes after clear and zero after destruction.
- **Revisit:** allocator or container changes.

## Bisect blames the wrong commit when the test is missing

- **Scope:** `git bisect run` with a filtered test, seen with CTest.
- **Symptom:** commits older than the test are marked good or bad instead of skipped.
- **Cause:** a filter that matches nothing exits 0; `--no-tests=error` turns it into "bad".
- **Change:** exit 125 when the test does not exist.
- **Guard:** scratch repository where one middle commit has no test; bisect must not mark it.
- **Revisit:** the runner gains a distinct "no tests" exit code.

## `git log -L :Name:file` misses indented functions

- **Scope:** code with indented namespace bodies, with and without `diff=cpp`.
- **Symptom:** `fatal: -L parameter 'Name' ... no match`.
- **Change:** use `-L <start>,<end>:file`.
- **Guard:** run it on any function inside an indented namespace.
- **Revisit:** a Git release that matches indented definitions.

## Homebrew LLVM sanitizer binaries hang on macOS

- **Scope:** Apple M4, Homebrew LLVM 21, Darwin 27.
- **Symptom:** ASan and libFuzzer binaries hang; TSan crashes.
- **Change:** use `/usr/bin/clang++` for ASan and TSan; fuzz on Linux, since Apple Clang has no libFuzzer.
- **Guard:** build a trivial program with `-fsanitize=address` and run it with a time limit.
- **Revisit:** LLVM or macOS upgrade.
