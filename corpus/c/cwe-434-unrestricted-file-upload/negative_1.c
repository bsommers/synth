#include <stdio.h>
#include <stdlib.h>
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
    const char *dot = strrchr(filename, '.');
    if (dot == NULL || !extension_allowed(filename)) {
        return -1;
    }
    char path[512];
    unsigned int r1 = (unsigned int)rand();
    unsigned int r2 = (unsigned int)rand();
    snprintf(path, sizeof path, "%s/%08x%08x%s", upload_dir, r1, r2, dot);
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(data, 1, len, f);
    fclose(f);
    return 0;
}
