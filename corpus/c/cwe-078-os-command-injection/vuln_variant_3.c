#include <stdlib.h>

void run_maintenance_task(const char *user_supplied_command) {
    // GOLD: CWE-078
    system(user_supplied_command);
}
