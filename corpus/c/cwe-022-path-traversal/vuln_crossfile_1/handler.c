#include <stdio.h>
#include "sink.h"

FILE *handle_download_request(const char *user_filename) {
    char path[512];
    // SOURCE: CWE-022
    snprintf(path, sizeof path, "/var/www/documents/%s", user_filename);
    return read_file(path);
}
