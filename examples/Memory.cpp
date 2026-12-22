#include <algorithm>
#include <cstddef>
#include <exception>
#include <iostream>
#include <memory_resource>
#include <vector>

namespace
{
	class Meter final : public std::pmr::memory_resource
	{
	public:
		std::size_t Calls{};
		std::size_t Live{};
		std::size_t Peak{};

	private:
		void* do_allocate(const std::size_t bytes, const std::size_t alignment) override
		{
			auto* storage = std::pmr::new_delete_resource()->allocate(bytes, alignment);
			++Calls;
			Live += bytes;
			Peak = std::max(Peak, Live);
			return storage;
		}

		void do_deallocate(void* storage, const std::size_t bytes, const std::size_t alignment) override
		{
			std::pmr::new_delete_resource()->deallocate(storage, bytes, alignment);
			Live -= bytes;
		}

		[[nodiscard]] bool do_is_equal(const std::pmr::memory_resource& other) const noexcept override
		{
			return this == &other;
		}
	};

	[[nodiscard]] bool Run(const bool reserve)
	{
		constexpr std::size_t Count{ 100000 };
		Meter meter;
		bool valid{};
		{
			std::pmr::vector<int> values{ &meter };
			if (reserve)
			{
				values.reserve(Count);
			}
			for (std::size_t i = 0; i < Count; ++i)
			{
				values.push_back(static_cast<int>(i));
			}
			const auto bytes = meter.Live;
			values.clear();
			valid = values.empty() && (bytes >= Count * sizeof(int)) && (meter.Live == bytes);
			std::cout << (reserve ? "reserved" : "growing") << ',' << meter.Calls << ',' << meter.Peak << ',' << meter.Live;
		}
		std::cout << ',' << meter.Live << '\n';
		return valid && (meter.Live == 0);
	}
}

int main()
{
	try
	{
		std::cout << "strategy,calls,peak_bytes,after_clear_bytes,after_destroy_bytes\n";
		return (Run(false) && Run(true)) ? 0 : 1;
	}
	catch (const std::exception& error)
	{
		std::cerr << error.what() << '\n';
		return 1;
	}
}
