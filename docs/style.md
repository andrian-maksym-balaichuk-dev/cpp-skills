# C++ style guide

Follow the closest project instructions, formatter, build target and existing public contract first. Apply these defaults to new code. Keep formatting changes separate from behavior changes.

## Names and layout

| Element | Example |
|---|---|
| Namespace | `routing::detail` |
| File pair and test | `Vehicle.h`, `Vehicle.cpp`, `VehicleTest.cpp` |
| Type and scoped enumerator | `Decision::TooTall` |
| Function | `CanPass`, `EvaluateHeight` |
| Constant with units | `MaxHeightCm` |
| Local or parameter | `heightCm` |
| Private member | `m_heightCm` |

Use tabs of width four, Allman braces and a 120-column limit. Indent namespace bodies. Prefer #pragma once. Put the required PCH first, followed by the matching header, other project headers and standard headers in separate blocks. Keep public headers self-contained. Keep templates and constexpr definitions visible to consumers.

## Make the missing case explicit

A missing restriction and a measured height limit convey different information. Let the caller own the policy for missing data.

```cpp
#include <optional>

namespace routing
{
	enum class Decision
	{
		Unknown,
		Allowed,
		TooTall
	};

	[[nodiscard]] constexpr Decision EvaluateHeight(const int vehicleCm, const std::optional<int> limitCm) noexcept
	{
		if ((vehicleCm <= 0) || !limitCm || (*limitCm <= 0))
		{
			return Decision::Unknown;
		}
		return (vehicleCm > *limitCm) ? Decision::TooTall : Decision::Allowed;
	}
}

static_assert(routing::EvaluateHeight(400, 380) == routing::Decision::TooTall);
static_assert(routing::EvaluateHeight(380, 380) == routing::Decision::Allowed);
static_assert(routing::EvaluateHeight(380, std::nullopt) == routing::Decision::Unknown);
static_assert(routing::EvaluateHeight(380, 0) == routing::Decision::Unknown);
```

This example models one inclusive numeric limit. Production eligibility depends on the applicable rules and validated input.

## Review before merging

- Prefer value semantics and RAII. Identify the owner of every borrowed view and the operation that invalidates it.
- Use explicit conversions, early returns, const locals and named units. Add noexcept only where exceptions cannot escape.
- Preserve the consumer's minimum language version. Keep implementation details private and test installed public headers.
- Use GivenXWhenYThenZ names for behavior tests. Cover empty, boundary, invalid and repeated operations. Keep assertions effective in Release.
- Explain surprising constraints in comments. Record a confirmed regression in [lessons](lessons.md) with a reproducible guard.
- Use `type(scope): Summary` commit subjects, imperative and focused. Omit automated signatures, generator credits and tool co-author trailers. Preserve real contributor credit.
