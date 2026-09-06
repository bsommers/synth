#include <stddef.h>

static const char *const API_KEY = "sk_live_51Hxxxxxxxxxxxxxxxxxxxxxxxxx";

static void authenticate(const char *key) {
    (void)key;
}

void connect_to_api(void) {
    // GOLD: CWE-798
    authenticate(API_KEY);
}
