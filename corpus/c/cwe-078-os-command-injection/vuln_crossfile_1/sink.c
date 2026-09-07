#include <stdlib.h>
#include "sink.h"

int execute(const char *command) {
    // GOLD: CWE-078
    return system(command);
}
