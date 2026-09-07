#include <string.h>

struct session {
    unsigned int user_id;
    unsigned char is_admin;
};

static struct session load(const unsigned char *bytes) {
    struct session s;
    // GOLD: CWE-502
    memcpy(&s, bytes, sizeof s);
    return s;
}

static struct session decode_session(const unsigned char *raw) {
    return load(raw);
}

struct session handle_session_cookie(const unsigned char *untrusted_bytes) {
    // SOURCE: CWE-502
    return decode_session(untrusted_bytes);
}
