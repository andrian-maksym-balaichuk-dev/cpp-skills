# C++ style, by example

The rules live in one place, [cpp-code](../skills/cpp-code/SKILL.md), with [cpp-design](../skills/cpp-design/SKILL.md) for types and the [style files](../skills/cpp-code/assets/) for tooling. This page shows why they matter. Local project rules win.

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
