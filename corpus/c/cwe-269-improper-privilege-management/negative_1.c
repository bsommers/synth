#include <unistd.h>

static void perform_privileged_setup(void) {
}

static void handle_untrusted_requests(void) {
}

int run_as_service(uid_t unprivileged_uid) {
    perform_privileged_setup();
    if (setuid(unprivileged_uid) != 0) {
        return -1;
    }
    if (getuid() != unprivileged_uid || geteuid() != unprivileged_uid) {
        return -1;
    }
    handle_untrusted_requests();
    return 0;
}
