---
name: cpp-code
description: "Use when writing C++: match the repo's style, house defaults only where it has none. Naming, files, ownership, enums, errors, modern C++."
---

# C++ Code

The repo's style wins (`budget`): CLAUDE.md/AGENTS.md, `.clang-format`, `.clang-tidy`, neighboring code. Everything below is the default for new projects or where the repo has no precedent. Keep the project's minimum standard. If it has no style files, offer the ones in `assets/`.

## Files
- App: `src/<module>/Unit.h` and `Unit.cpp`. Library: `include/<library>/` public, `src/` private. Test: `UnitTest.cpp`. Add new sources to their target.
- Only templates, `inline` and `constexpr` bodies in headers. `#pragma once`.
- Angle includes in blocks: `pch.h` then own header; project; standard. No `using namespace` in headers.

## Names
| What | Style |
|---|---|
| Namespace | lowercase |
| Type, enumerator, function | PascalCase; functions are verbs or questions |
| Constant | PascalCase with unit: `MaxHeightCm` |
| Local, parameter | camelCase |
| Private member | `m_count` |

## Layout
- Tabs (width 4), Allman braces, 120 columns, indented namespaces, `a::b::c`.
- Braces on every `if`, `for`, `while`, on their own lines; never a loop body on the loop's line.
- Loop counters and sizes are `std::size_t` where the values allow it.
- Parenthesise each comparison in a compound condition, and ternary conditions.

## Functions and interfaces
- One function, one job; split it when a comment is needed to separate its halves.
- File-local helpers in an anonymous namespace. Named `constexpr` with brace init, no magic numbers.
- Guard clauses, early return, no `else` after `return`. Prefix `++i`.
- `const` on locals and on by-value parameters in definitions. `auto` when the right side shows the type.
- `[[nodiscard]]` on results that matter, `explicit` single-argument constructors, `noexcept` on moves, `swap` and functions that cannot fail. `constexpr` where compile-time evaluation is possible.
- Return values, not out-parameters. `std::span` / `std::string_view` for read-only input.

## Ownership
- RAII, no naked `new`/`delete`. `unique_ptr` owns; raw pointer or reference observes; `shared_ptr` only for real shared lifetime.
- Rule of zero; otherwise all five. A stored view needs a stated lifetime and invalidating operation.

## Enums and errors
- `enum class`, with `Unknown` or `None` when no answer is valid. List every enumerator (`-Wswitch-enum` flags a missing one despite `default:`); `default:` asserts and returns the safe value. Mark `[[fallthrough]]`.
- Expected failure is a value (`optional`, `expected`); unexpected failure throws. Destructors never throw. `assert` is for programmer errors, never input validation.
- Validate external input before narrowing or indexing.

## Output
C++23: `std::print`/`println`. Older standards: what the project already uses (`iostream`; `std::format` from C++20).

## Modern C++ (when the standard allows)
ranges over raw search loops, `std::format`, `span`, `expected`, concepts over SFINAE, `std::numbers`, defaulted `<=>`.

Format with the repo's formatter, not by hand.

Unknown bug: `debugging` first. Speed work: `cpp-performance` baseline first. Types and splitting: `cpp-design`. Comments: `code-comments`. Before done: `verify`.
