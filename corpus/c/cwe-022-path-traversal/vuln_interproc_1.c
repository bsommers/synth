#include <stdio.h>

static FILE *read_file(const char *path) {
    // GOLD: CWE-022
    return fopen(path, "rb");
}

static FILE *resolve_and_read(const char *base_dir, const char *user_filename) {
    char path[512];
    snprintf(path, sizeof path, "%s/%s", base_dir, user_filename);
    return read_file(path);
}

FILE *handle_download_request(const char *user_filename) {
    // SOURCE: CWE-022
    return resolve_and_read("/var/www/documents", user_filename);
}
