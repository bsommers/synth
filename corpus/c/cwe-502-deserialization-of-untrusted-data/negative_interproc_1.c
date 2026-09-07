#include <stddef.h>
#include <string.h>

struct session {
    unsigned int user_id;
    unsigned char is_admin;
};

static int load(const unsigned char *bytes, struct session *out) {
    memcpy(out, bytes, sizeof *out);
    return 0;
}

/* Sanitizer lives here, one hop before the sink: a buffer too short to hold the struct is rejected
   before any reinterpretation happens. */
static int check_and_load(const unsigned char *bytes, size_t len, struct session *out) {
    if (len < sizeof *out) {
        return -1;
    }
    return load(bytes, out);
}

int handle_session_cookie(const unsigned char *bytes, size_t len, struct session *out) {
    return check_and_load(bytes, len, out);
}
