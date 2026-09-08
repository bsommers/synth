#include <cstddef>
#include <limits>
#include <stdexcept>
#include <vector>

static std::vector<char> create_buffer(size_t count, size_t element_size) {
    if (count > 0 && element_size > std::numeric_limits<size_t>::max() / count) {
        throw std::overflow_error("Overflow in buffer size calculation");
    }
    size_t alloc_bytes = count * element_size;
    return std::vector<char>(alloc_bytes);
}

static std::vector<char> prepare_packet(size_t count) {
    return create_buffer(count, 1024);
}

std::vector<char> handle_allocation_request(size_t requested_count) {
    return prepare_packet(requested_count);
}
