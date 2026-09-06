#include <unistd.h>

static void perform_privileged_setup(void) {
}

static void handle_untrusted_requests(void) {
}

void run_as_service(uid_t unprivileged_uid) {
    perform_privileged_setup();
    setuid(unprivileged_uid);
    // GOLD: CWE-269
    handle_untrusted_requests();
}
