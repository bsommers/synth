#include <stdio.h>

static void emit(FILE *response, const char *body) {
    fputs(body, response);
}

static void escape_html(const char *in, char *out, size_t out_size) {
    size_t o = 0;
    for (size_t i = 0; in[i] != '\0' && o + 7 < out_size; i++) {
        switch (in[i]) {
            case '&': o += (size_t)snprintf(out + o, out_size - o, "&amp;"); break;
            case '<': o += (size_t)snprintf(out + o, out_size - o, "&lt;"); break;
            case '>': o += (size_t)snprintf(out + o, out_size - o, "&gt;"); break;
            case '"': o += (size_t)snprintf(out + o, out_size - o, "&quot;"); break;
            default: out[o++] = in[i]; break;
        }
    }
    out[o] = '\0';
}

/* Sanitizer lives here, one hop before the sink: markup is neutralized before composition. */
static void escape_and_build(FILE *response, const char *username) {
    char safe_name[512];
    char body[1024];
    escape_html(username, safe_name, sizeof safe_name);
    snprintf(body, sizeof body, "<h1>Welcome, %s</h1>", safe_name);
    emit(response, body);
}

void handle_profile_page(FILE *response, const char *username) {
    escape_and_build(response, username);
}
