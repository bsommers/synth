#include <stdio.h>
#include <unistd.h>
#include <fcntl.h>

int write_log_file(const char *filepath, const char *data) {
    if (access(filepath, W_OK) == 0) {
        // GOLD: CWE-367
        FILE *fp = fopen(filepath, "w");
        if (!fp) {
            return -1;
        }
        fputs(data, fp);
        fclose(fp);
        return 0;
    }
    return -1;
}
