#include <stdio.h>

void read_log_tail(const char *filename, char *out, int out_size) {
    char command[256];
    snprintf(command, sizeof command, "tail -n 20 %s", filename);
    // GOLD: CWE-078
    FILE *pipe = popen(command, "r");
    if (pipe == NULL) {
        return;
    }
    if (fgets(out, out_size, pipe) == NULL) {
        out[0] = '\0';
    }
    pclose(pipe);
}
