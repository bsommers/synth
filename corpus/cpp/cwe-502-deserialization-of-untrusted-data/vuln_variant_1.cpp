#include <cstring>

struct UserRecord {
    int id;
    char name[32];
    void (*action)();
};

void parse_user_record(const char* raw_network_bytes) {
    UserRecord record;
    // Insecure deserialization via raw memory copy containing function pointers
    // GOLD: CWE-502
    std::memcpy(&record, raw_network_bytes, sizeof(UserRecord));
}
