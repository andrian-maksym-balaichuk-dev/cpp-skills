---
name: cpp-code
description: "Write or refactor idiomatic C++ in an existing codebase. Use for naming, interfaces, file layout, ownership and maintainability."
---

# C++ Implementation

Read the closest AGENTS.md, build target, formatter, tidy rules and two neighboring units with tests. Report conflicts only if they affect the change. The project's public contract and local rules win. Keep its minimum standard. A C++17 library must still compile for C++17 consumers.

## Fit the surrounding code

- In a CLI keep private pairs in src/<module>/Unit.h and Unit.cpp. In a packaged library put exported headers in include/<library>/ and private implementation in src/. List new sources in their target. Keep templates, inline and constexpr definitions available to callers.
- Default to tabs of width 4, Allman braces, 120 columns, indented lowercase namespaces and #pragma once. Use angle includes with required PCH first, own header next, project then standard headers in separate blocks. Run the project's formatter on changed lines.
- Use PascalCase for files, types, scoped enumerators, named constants and functions. Use verbs or questions for calls, camelCase for parameters and locals, m_ for private data. Encode units in names such as MaxHeightCm. Use braces for control flow and parenthesize compound comparisons.
- Prefer early exits, const locals, prefix increment and explicit single-argument conversions. Use [[nodiscard]] for meaningful results. Use auto when the initializer communicates the type. Name the invariant before adding a comment. Explain surprising constraints, ownership or units in comments.

## Check the API

Prefer return values and rule-of-zero types. Give each resource one owner. Use unique_ptr for exclusive dynamic ownership and shared_ptr only with a real shared lifetime. For span and string_view, identify the owner and invalidating operations. Return owned storage for escaping results unless lifetime is explicit. Mark noexcept only when failure cannot escape. Map malformed input into the project's error model before narrowing or indexing. Handle every enum value and provide a safe invalid-input path.

Build changed targets, compile affected headers in isolation and exercise public behavior. Return the changed contract, validation and remaining limitations.

