#include <vector>
#include <cstring>

struct HeaderPayload {
    int magic;
    int payload_type;
};

HeaderPayload deserialize_header(const std::vector<char>& bytes) {
    HeaderPayload payload;
    // Deserializing unvalidated binary bytes directly into struct
    // GOLD: CWE-502
    std::memcpy(&payload, bytes.data(), sizeof(HeaderPayload));
    return payload;
}
