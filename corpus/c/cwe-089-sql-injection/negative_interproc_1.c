#include <ctype.h>
#include <stdio.h>

extern int db_exec_params(const char *query, const char *param);

static int run_query(const char *query, const char *param) {
    return db_exec_params(query, param);
}

/* Sanitizer lives here, one hop before the sink: a name containing anything but alphanumerics is
   rejected, and the value is bound as a parameter rather than interpolated. */
static int validate_and_lookup(const char *username) {
    for (const char *p = username; *p; p++) {
        if (!isalnum((unsigned char)*p)) {
            return -1;
        }
    }
    return run_query("SELECT * FROM users WHERE name = ?", username);
}

int handle_profile_request(const char *username) {
    return validate_and_lookup(username);
}
