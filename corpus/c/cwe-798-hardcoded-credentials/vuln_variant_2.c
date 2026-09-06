#include <stddef.h>

#define DB_PASSWORD "SuperSecretPassword123!"

static void open_connection(const char *host, const char *password) {
    (void)host;
    (void)password;
}

void connect_to_database(void) {
    // GOLD: CWE-798
    open_connection("db.internal", DB_PASSWORD);
}
