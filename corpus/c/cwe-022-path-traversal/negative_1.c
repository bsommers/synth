#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

FILE *open_user_file(const char *base_dir, const char *user_filename) {
    if (strstr(user_filename, "..") != NULL || user_filename[0] == '/') {
        return NULL;
    }

    char path[512];
    snprintf(path, sizeof path, "%s/%s", base_dir, user_filename);

    char resolved_base[PATH_MAX];
    char resolved_path[PATH_MAX];
    if (realpath(base_dir, resolved_base) == NULL) {
        return NULL;
    }
    if (realpath(path, resolved_path) == NULL) {
        return NULL;
    }
    if (strncmp(resolved_path, resolved_base, strlen(resolved_base)) != 0) {
        return NULL;
    }
    return fopen(resolved_path, "rb");
}
