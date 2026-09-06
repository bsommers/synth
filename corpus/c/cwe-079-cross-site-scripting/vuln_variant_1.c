#include <stdio.h>

void render_greeting(char *out, size_t out_size, const char *username) {
    // GOLD: CWE-079
    snprintf(out, out_size, "<h1>Welcome, %s</h1>", username);
}
