#include <stdio.h>
#include <string.h>

void render_comment(char *out, size_t out_size, const char *comment) {
    strncpy(out, "<p>", out_size - 1);
    out[out_size - 1] = '\0';
    // GOLD: CWE-079
    strncat(out, comment, out_size - strlen(out) - 1);
    strncat(out, "</p>", out_size - strlen(out) - 1);
}
