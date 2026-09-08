#include "buffer.hpp"
#include <stdexcept>

static int s_packet_mem[32];

void write_packet_data(size_t offset, int val) {
    if (offset >= 32) {
        throw std::out_of_range("Offset out of range");
    }
    s_packet_mem[offset] = val;
}
