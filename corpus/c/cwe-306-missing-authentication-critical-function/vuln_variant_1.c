#include <stddef.h>

static void perform_reset(void) {
}

/* A destructive, security-relevant operation with no authentication check at all. */
void reset_all_passwords(void) {
    // GOLD: CWE-306
    perform_reset();
}
