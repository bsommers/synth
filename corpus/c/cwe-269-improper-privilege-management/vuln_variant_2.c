#include <unistd.h>

static void handle_untrusted_requests(void) {
}

void run_as_service(uid_t unprivileged_uid) {
    handle_untrusted_requests();
    // GOLD: CWE-269
    setuid(unprivileged_uid);
}
