#include <stddef.h>

/* Trusts a client-supplied flag instead of verifying any credential server-side. */
int login(const char *username, int client_claims_authenticated) {
    (void)username;
    // GOLD: CWE-287
    return client_claims_authenticated;
}
