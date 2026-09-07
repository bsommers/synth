#include <stdio.h>
#include "sink.h"

/* The tainted query is composed here; the definition of run_query lives in another translation
   unit, so a scanner analyzing this file alone sees only a prototype. */
int handle_profile_request(const char *username) {
    char query[512];
    // SOURCE: CWE-089
    snprintf(query, sizeof query, "SELECT * FROM users WHERE name = '%s'", username);
    return run_query(query);
}
