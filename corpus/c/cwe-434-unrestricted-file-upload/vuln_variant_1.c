#include <stdio.h>

int save_upload(const char *upload_dir, const char *filename, const char *data, size_t len) {
    char path[512];
    snprintf(path, sizeof path, "%s/%s", upload_dir, filename);
    // GOLD: CWE-434
    FILE *f = fopen(path, "wb");
    if (f == NULL) {
        return -1;
    }
    fwrite(data, 1, len, f);
    fclose(f);
    return 0;
}
