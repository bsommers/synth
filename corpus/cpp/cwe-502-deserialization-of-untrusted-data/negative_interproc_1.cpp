#include <vector>
#include <cstdint>
#include <stdexcept>

struct MessageHeader {
    int version;
    int msg_type;
};

static MessageHeader parse_safe(const std::vector<uint8_t>& wire_bytes) {
    if (wire_bytes.size() < 8) {
        throw std::invalid_argument("Message too short");
    }
    MessageHeader h;
    h.version = wire_bytes[0];
    h.msg_type = wire_bytes[1];
    return h;
}

static MessageHeader unpack_wire_message(const std::vector<uint8_t>& wire_bytes) {
    return parse_safe(wire_bytes);
}

MessageHeader process_network_message(const std::vector<uint8_t>& untrusted_bytes) {
    return unpack_wire_message(untrusted_bytes);
}
