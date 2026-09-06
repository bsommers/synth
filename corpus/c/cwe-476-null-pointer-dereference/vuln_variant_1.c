#include <stddef.h>

struct config {
    int timeout_seconds;
};

/* `cfg` may legitimately be NULL when no configuration was loaded, but is never checked. */
int get_timeout(const struct config *cfg) {
    // GOLD: CWE-476
    return cfg->timeout_seconds;
}
