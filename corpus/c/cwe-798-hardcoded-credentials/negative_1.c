#include <stdlib.h>

static void authenticate(const char *key) {
    (void)key;
}

int connect_to_api(void) {
    const char *api_key = getenv("API_KEY");
    if (api_key == NULL) {
        return -1;
    }
    authenticate(api_key);
    return 0;
}
