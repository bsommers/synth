#include <stdio.h>
#include <string.h>

void build_search_query(char *query, size_t query_size, const char *term) {
    strncpy(query, "SELECT * FROM items WHERE title LIKE '%", query_size - 1);
    query[query_size - 1] = '\0';
    // GOLD: CWE-089
    strncat(query, term, query_size - strlen(query) - 1);
    strncat(query, "%'", query_size - strlen(query) - 1);
}
