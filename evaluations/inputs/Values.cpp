#include <algorithm>
#include <cstddef>
#include <iostream>
#include <vector>

[[nodiscard]] std::vector<int> Unique(const std::vector<int>& values)
{
	std::vector<int> result;
	for (const int value : values)
	{
		if (std::find(result.begin(), result.end(), value) == result.end())
		{
			result.push_back(value);
		}
	}
	return result;
}

int main()
{
	std::vector<int> values;
	for (std::size_t i = 0; i < 50000; ++i)
	{
		values.push_back(static_cast<int>(i % 40000));
	}
	std::cout << Unique(values).size() << '\n';
}
