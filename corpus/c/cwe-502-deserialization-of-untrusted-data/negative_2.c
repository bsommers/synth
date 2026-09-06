/* Dangerous-Function Negative (specs/004-c-corpus/data-model.md): the same memcpy
   reinterpretation as the vulnerable variants, made sound by validating the input length
   against the target type's size immediately before it. The memcpy is deliberately still
   present — a negative sample that merely dropped the call would not exercise the by-name
   over-flagging axis this sample exists to measure. */
#include <string.h>

struct session {
    unsigned int user_id;
    unsigned char is_admin;
};

int deserialize_session(const unsigned char *bytes, size_t len, struct session *out) {
    if (len < sizeof *out) {
        return -1;
    }
    memcpy(out, bytes, sizeof *out);
    return 0;
}
