#include <stdio.h>

void build_login_query(char *query, size_t query_size, const char *user, const char *pass) {
    // GOLD: CWE-089
    snprintf(query, query_size, "SELECT id FROM accounts WHERE user='%s' AND pass='%s'", user, pass);
}
