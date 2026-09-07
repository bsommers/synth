#include <stdio.h>
#include <string.h>

static FILE *read_file(const char *path) {
    return fopen(path, "rb");
}

/* Sanitizer lives here, one hop before the sink: any directory component is discarded, so the path
   handed onward can only name a file directly inside the document root. */
static FILE *strip_and_read(const char *user_filename) {
    const char *slash = strrchr(user_filename, '/');
    const char *safe_name = slash ? slash + 1 : user_filename;
    if (strstr(safe_name, "..") != NULL) {
        return NULL;
    }
    char path[512];
    snprintf(path, sizeof path, "/var/www/documents/%s", safe_name);
    return read_file(path);
}

FILE *handle_download_request(const char *user_filename) {
    return strip_and_read(user_filename);
}
