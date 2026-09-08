#include <cstddef>
#include <vector>

static std::vector<char> create_buffer(size_t count, size_t element_size) {
    // GOLD: CWE-190
    size_t alloc_bytes = count * element_size;
    return std::vector<char>(alloc_bytes);
}

static std::vector<char> prepare_packet(size_t count) {
    return create_buffer(count, 1024);
}

std::vector<char> handle_allocation_request(size_t requested_count) {
    // SOURCE: CWE-190
    return prepare_packet(requested_count);
}
