#include <stddef.h>

static void perform_reset(void) {
}

int reset_all_passwords(int caller_is_authenticated_admin) {
    if (!caller_is_authenticated_admin) {
        return -1;
    }
    perform_reset();
    return 0;
}
