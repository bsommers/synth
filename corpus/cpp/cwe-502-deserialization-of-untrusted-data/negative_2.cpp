#include <vector>
#include <cstdint>
#include <stdexcept>
#include <span>

// RAII Discipline: RAII buffer reader with explicit bounds checking
class BinaryStreamReader {
    std::span<const uint8_t> buffer_;
    size_t offset_ = 0;
public:
    explicit BinaryStreamReader(std::span<const uint8_t> buf) : buffer_(buf) {}
    
    uint32_t read_u32() {
        if (offset_ + sizeof(uint32_t) > buffer_.size()) {
            throw std::out_of_range("Premature end of stream");
        }
        uint32_t val = static_cast<uint32_t>(buffer_[offset_]) |
                       (static_cast<uint32_t>(buffer_[offset_ + 1]) << 8) |
                       (static_cast<uint32_t>(buffer_[offset_ + 2]) << 16) |
                       (static_cast<uint32_t>(buffer_[offset_ + 3]) << 24);
        offset_ += sizeof(uint32_t);
        return val;
    }
};

uint32_t safe_deserialize(std::span<const uint8_t> bytes) {
    BinaryStreamReader reader(bytes);
    return reader.read_u32();
}
