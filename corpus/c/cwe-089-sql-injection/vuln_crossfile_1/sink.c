#include "sink.h"

extern int db_exec(const char *query);

int run_query(const char *query) {
    // GOLD: CWE-089
    return db_exec(query);
}
