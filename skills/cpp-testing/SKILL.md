---
name: cpp-testing
description: "Use when adding, changing or debugging C++ tests: bug fixes, edge cases, GoogleTest, CTest, coverage, sanitizers, CI failures."
---

# C++ Testing

Follow the neighboring harness. A bug fix starts with a test that fails without it; never discard local edits to prove that.

- Where the repo has no convention: `<Unit>Test.cpp`, names `GivenXWhenYThenZ`, one behavior each, `// Given`, `// When`, `// Then` sections.
- Reuse fixtures; `TEST_P` or tables for many inputs; `static_assert` for type properties.
- Cover normal, empty, boundary (below, at, above), malformed, repeated use and cleanup.
- GoogleTest: no underscores in suite or test names; `ASSERT_*` returns early, so cleanup belongs in RAII or `TearDown`. Replay saved fuzz inputs in CI.
- Test the public API, not `detail`. Checks must stay active in Release.
- Deterministic seeds, print failing input. Coordinate threads with latches or barriers, never sleeps.
- Interchangeable implementations share a contract test. Libraries: clean `find_package` consumer, headers compile alone, header-only links two translation units.
- Network tests are opt-in. Never silence warnings or loosen tolerance to pass.
- Keep the project's coverage target.

Run the focused test, then the suite, then the project's ASan/UBSan and lint configurations; TSan separately. Zero tests discovered is a failure. Report commands, pass counts and skips with reasons.
