#include "buffer.hpp"

static int s_packet_mem[32];

void write_packet_data(size_t offset, int val) {
    // GOLD: CWE-787
    s_packet_mem[offset] = val;
}
