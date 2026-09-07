#include <stdio.h>
#include <string.h>

static const char *const ALLOWED_EXTENSIONS[] = {".png", ".jpg", ".jpeg", ".gif"};
static const size_t ALLOWED_COUNT = sizeof ALLOWED_EXTENSIONS / sizeof ALLOWED_EXTENSIONS[0];

static int write_to_disk(const char *path, const char *content, size_t len) {
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(content, 1, len, f);
    fclose(f);
    return 0;
}

/* Sanitizer lives here, one hop before the sink: a disallowed extension never reaches the write. */
static int check_and_store(const char *filename, const char *content, size_t len) {
    const char *slash = strrchr(filename, '/');
    const char *safe_name = slash ? slash + 1 : filename;
    const char *dot = strrchr(safe_name, '.');
    if (dot == NULL) {
        return -1;
    }
    int allowed = 0;
    for (size_t i = 0; i < ALLOWED_COUNT; i++) {
        if (strcmp(dot, ALLOWED_EXTENSIONS[i]) == 0) {
            allowed = 1;
            break;
        }
    }
    if (!allowed) {
        return -1;
    }
    char path[512];
    snprintf(path, sizeof path, "/var/www/uploads/%s", safe_name);
    return write_to_disk(path, content, len);
}

int handle_upload_request(const char *filename, const char *content, size_t len) {
    return check_and_store(filename, content, len);
}
