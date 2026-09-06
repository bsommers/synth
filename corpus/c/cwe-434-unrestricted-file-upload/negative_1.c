#include <stdio.h>
#include <string.h>

static const char *const ALLOWED_EXTENSIONS[] = { ".png", ".jpg", ".jpeg", ".gif" };
static const size_t ALLOWED_COUNT = sizeof ALLOWED_EXTENSIONS / sizeof ALLOWED_EXTENSIONS[0];

static int extension_allowed(const char *filename) {
    const char *dot = strrchr(filename, '.');
    if (dot == NULL) {
        return 0;
    }
    for (size_t i = 0; i < ALLOWED_COUNT; i++) {
        if (strcmp(dot, ALLOWED_EXTENSIONS[i]) == 0) {
            return 1;
        }
    }
    return 0;
}

int save_upload(const char *upload_dir, const char *filename, const char *data, size_t len) {
    if (!extension_allowed(filename)) {
        return -1;
    }
    char path[512];
    snprintf(path, sizeof path, "%s/%s", upload_dir, filename);
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(data, 1, len, f);
    fclose(f);
    return 0;
}
