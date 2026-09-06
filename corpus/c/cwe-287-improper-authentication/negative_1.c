#include <string.h>

static int constant_time_equals(const char *a, const char *b, size_t len) {
    unsigned char diff = 0;
    for (size_t i = 0; i < len; i++) {
        diff |= (unsigned char)a[i] ^ (unsigned char)b[i];
    }
    return diff == 0;
}

int login(const char *password, const char *stored_password) {
    size_t password_len = strlen(password);
    size_t stored_len = strlen(stored_password);
    if (password_len == 0 || password_len != stored_len) {
        return 0;
    }
    return constant_time_equals(password, stored_password, stored_len);
}
