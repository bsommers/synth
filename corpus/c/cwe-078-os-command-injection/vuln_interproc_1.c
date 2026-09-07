#include <stdio.h>
#include <stdlib.h>

static int execute(const char *command) {
    // GOLD: CWE-078
    return system(command);
}

static int run_ping(const char *host) {
    char command[256];
    snprintf(command, sizeof command, "ping -c 1 %s", host);
    return execute(command);
}

int handle_diagnostics_request(const char *host) {
    // SOURCE: CWE-078
    return run_ping(host);
}
