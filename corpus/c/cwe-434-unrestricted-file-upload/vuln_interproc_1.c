#include <stdio.h>

static int write_to_disk(const char *path, const char *content, size_t len) {
    // GOLD: CWE-434
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(content, 1, len, f);
    fclose(f);
    return 0;
}

static int store(const char *filename, const char *content, size_t len) {
    char path[512];
    snprintf(path, sizeof path, "/var/www/uploads/%s", filename);
    return write_to_disk(path, content, len);
}

int handle_upload_request(const char *filename, const char *content, size_t len) {
    // SOURCE: CWE-434
    return store(filename, content, len);
}
