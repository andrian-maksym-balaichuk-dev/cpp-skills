#include <cstddef>
#include <cstdint>
#include <iostream>
#include <vector>

[[nodiscard]] std::int64_t Area(const int width, const int height)
{
	return width * height;
}

[[nodiscard]] int At(const std::vector<int>& values, const int index)
{
	return values[static_cast<std::size_t>(index)];
}

int main()
{
	std::cout << Area(100000, 100000) << ' ' << At({ 1, 2, 3 }, 3) << '\n';
}
