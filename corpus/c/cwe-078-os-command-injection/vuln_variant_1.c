#include <stdio.h>
#include <stdlib.h>

void ping_host(const char *host) {
    char command[256];
    snprintf(command, sizeof command, "ping -c 1 %s", host);
    // GOLD: CWE-078
    system(command);
}
