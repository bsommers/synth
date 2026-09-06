#include <stddef.h>

struct prepared_query {
    const char *sql;
    const char *params[4];
    size_t param_count;
};

struct prepared_query build_user_query(const char *username) {
    struct prepared_query q = {
        .sql = "SELECT * FROM users WHERE name = ?",
        .params = { username },
        .param_count = 1,
    };
    return q;
}
