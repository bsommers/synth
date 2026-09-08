#include <vector>
#include <stdexcept>

// RAII container discipline: negative sample wrapping buffer with bounds verification
class SafeBufferReader {
    std::vector<char> data_;
public:
    explicit SafeBufferReader(std::vector<char> d) : data_(std::move(d)) {}
    char read_at(size_t index) const {
        return data_.at(index); // throws std::out_of_range on invalid index
    }
};

char fetch_byte(const SafeBufferReader& reader, size_t idx) {
    return reader.read_at(idx);
}
