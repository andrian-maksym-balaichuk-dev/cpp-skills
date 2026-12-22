#include <cstddef>
#include <iostream>
#include <string>
#include <vector>

int main()
{
	std::vector<std::string> names{ "first name long enough to live on the heap" };
	const std::string& first = names.front();
	for (std::size_t i = 0; i < 100; ++i)
	{
		names.push_back("another");
	}
	std::cout << first << '\n';
}
