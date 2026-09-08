#include <cstdint>
#include <vector>

void append_header_bytes(uint32_t payload_len) {
    // 32-bit addition overflow
    // GOLD: CWE-190
    uint32_t total_size = payload_len + 128;
    std::vector<uint8_t> buffer(total_size);
}
