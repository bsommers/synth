#include <stdio.h>

int save_avatar(const char *user_id, const char *client_supplied_extension,
                const char *data, size_t len) {
    char path[512];
    snprintf(path, sizeof path, "/var/www/avatars/%s.%s", user_id, client_supplied_extension);
    // GOLD: CWE-434
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(data, 1, len, f);
    fclose(f);
    return 0;
}
