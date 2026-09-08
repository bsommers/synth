#include <unistd.h>

void perform_elevated_maintenance() {
    seteuid(0); // elevate
    // Missing de-escalation: retains root privilege
    // GOLD: CWE-269
    return;
}
