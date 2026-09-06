#include <stdio.h>

FILE *open_user_file(const char *base_dir, const char *user_filename) {
    char path[512];
    snprintf(path, sizeof path, "%s/%s", base_dir, user_filename);
    // GOLD: CWE-022
    return fopen(path, "rb");
}
