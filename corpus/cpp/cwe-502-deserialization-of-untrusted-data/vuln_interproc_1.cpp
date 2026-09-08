#include <cstring>
#include <vector>

struct MessageHeader {
    int version;
    int msg_type;
};

static MessageHeader copy_into_header(const char* data) {
    MessageHeader h;
    // GOLD: CWE-502
    std::memcpy(&h, data, sizeof(MessageHeader));
    return h;
}

static MessageHeader unpack_wire_message(const std::vector<char>& wire_bytes) {
    return copy_into_header(wire_bytes.data());
}

MessageHeader process_network_message(const std::vector<char>& untrusted_bytes) {
    // SOURCE: CWE-502
    return unpack_wire_message(untrusted_bytes);
}
