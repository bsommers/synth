#include <stdio.h>

extern int db_exec(const char *query);

static int run_query(const char *query) {
    // GOLD: CWE-089
    return db_exec(query);
}

static int lookup(const char *username) {
    char query[512];
    snprintf(query, sizeof query, "SELECT * FROM users WHERE name = '%s'", username);
    return run_query(query);
}

int handle_profile_request(const char *username) {
    // SOURCE: CWE-089
    return lookup(username);
}
