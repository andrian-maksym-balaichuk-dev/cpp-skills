---
name: cpp-testing
description: "Build regression tests for C++ behavior and contracts. Use for bug fixes, boundary conditions, package integration, sanitizers and CI failures."
---

# C++ Testing

Reduce the issue to the smallest public call that violates a named invariant. For a bug, demonstrate failure on the old behavior and success after the fix. Never overwrite local edits to reproduce an older revision.

- Follow the neighboring harness. Default to <Unit>Test.cpp, GivenXWhenYThenZ names and Given/When/Then sections. Use table tests for several values of one rule. Keep fixtures focused. Use static_assert for type properties. Runtime checks must remain active in Release.
- Include normal, empty, boundary, malformed, repeated-use and cleanup paths as applicable. Test zero, exact threshold and one unit on either side. Use deterministic seeds and report failing inputs. For concurrency coordinate with barriers or latches instead of sleeps.
- Exercise interchangeable components with a shared contract. For installed libraries build a clean consumer with find_package. Compile public headers independently. For header-only code link two translation units to expose ODR failures.
- Inspect CMakePresets.json before running workflows. List available presets. Run the focused case, target suite, then project-supported debug, ASan/UBSan and tidy checks. Run TSan separately when supported. Distinguish configuring, compiling and actually running tests. Treat zero discovered tests as a gap.
- Keep network cases opt-in. Avoid disabling warnings or relaxing tolerances to hide failures. Record the observed numeric error before choosing a tolerance.

Return commands, failures before and after, passed test counts and checks skipped with concrete reasons.

