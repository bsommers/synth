#include "buffer.hpp"
#include <cstddef>

void process_ingress_packet(size_t untrusted_offset, int payload) {
    // SOURCE: CWE-787
    write_packet_data(untrusted_offset, payload);
}
