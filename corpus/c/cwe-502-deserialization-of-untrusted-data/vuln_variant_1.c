#include <string.h>

struct session {
    unsigned int user_id;
    unsigned char is_admin;
};

/* Nothing establishes that `untrusted_bytes` is even sizeof(struct session) long. */
struct session deserialize_session(const unsigned char *untrusted_bytes) {
    struct session s;
    // GOLD: CWE-502
    memcpy(&s, untrusted_bytes, sizeof s);
    return s;
}
