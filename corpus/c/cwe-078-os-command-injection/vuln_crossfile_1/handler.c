#include <stdio.h>
#include "sink.h"

int handle_diagnostics_request(const char *host) {
    char command[256];
    // SOURCE: CWE-078
    snprintf(command, sizeof command, "ping -c 1 %s", host);
    return execute(command);
}
