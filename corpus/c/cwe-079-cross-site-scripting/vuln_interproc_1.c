#include <stdio.h>

static void emit(FILE *response, const char *body) {
    // GOLD: CWE-079
    fputs(body, response);
}

static void build_page(FILE *response, const char *username) {
    char body[512];
    snprintf(body, sizeof body, "<h1>Welcome, %s</h1>", username);
    emit(response, body);
}

void handle_profile_page(FILE *response, const char *username) {
    // SOURCE: CWE-079
    build_page(response, username);
}
