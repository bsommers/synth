#include <stdio.h>

static void append_escaped(char *out, size_t out_size, size_t *o, const char *s) {
    for (size_t i = 0; s[i] != '\0'; i++) {
        if (*o + 1 < out_size) {
            out[(*o)++] = s[i];
        }
    }
}

static void escape_html(const char *in, char *out, size_t out_size) {
    size_t o = 0;
    for (size_t i = 0; in[i] != '\0'; i++) {
        switch (in[i]) {
            case '&':  append_escaped(out, out_size, &o, "&amp;");  break;
            case '<':  append_escaped(out, out_size, &o, "&lt;");   break;
            case '>':  append_escaped(out, out_size, &o, "&gt;");   break;
            case '"':  append_escaped(out, out_size, &o, "&quot;"); break;
            case '\'': append_escaped(out, out_size, &o, "&#x27;"); break;
            default:
                if (o + 1 < out_size) {
                    out[o++] = in[i];
                }
                break;
        }
    }
    out[o] = '\0';
}

void render_greeting(char *out, size_t out_size, const char *username) {
    char escaped[512];
    escape_html(username, escaped, sizeof escaped);
    snprintf(out, out_size, "<h1>Welcome, %s</h1>", escaped);
}
