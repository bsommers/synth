#include <stdio.h>
#include <sys/stat.h>

int create_secret_file(const char *path, const char *content) {
    FILE *f = fopen(path, "w");
    if (f == NULL) {
        return -1;
    }
    fputs(content, f);
    fclose(f);
    // GOLD: CWE-276
    return chmod(path, 0777);
}
