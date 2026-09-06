#include <stdio.h>

void build_user_query(char *query, size_t query_size, const char *username) {
    // GOLD: CWE-089
    snprintf(query, query_size, "SELECT * FROM users WHERE name = '%s'", username);
}
