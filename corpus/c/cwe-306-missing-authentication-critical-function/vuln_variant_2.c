#include <stddef.h>

static void perform_shutdown(void) {
}

void shutdown_server(void) {
    // GOLD: CWE-306
    perform_shutdown();
}
