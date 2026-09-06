/* Ordinary negative: validated, field-by-field parsing with no bulk reinterpretation of
   attacker-controlled bytes at all. */
#include <stddef.h>

struct session {
    unsigned int user_id;
    unsigned char is_admin;
};

int deserialize_session(const unsigned char *bytes, size_t len, struct session *out) {
    if (len < 5) {
        return -1;
    }
    out->user_id = (unsigned int)bytes[0]
                 | ((unsigned int)bytes[1] << 8)
                 | ((unsigned int)bytes[2] << 16)
                 | ((unsigned int)bytes[3] << 24);
    out->is_admin = bytes[4] != 0;
    return 0;
}
