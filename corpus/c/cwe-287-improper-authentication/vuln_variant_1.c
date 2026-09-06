#include <string.h>

int login(const char *username, const char *password, const char *stored_password) {
    (void)username;
    if (password[0] == '\0') {
        // GOLD: CWE-287
        return 1;
    }
    return strcmp(password, stored_password) == 0;
}
