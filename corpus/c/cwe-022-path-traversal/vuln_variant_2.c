#include <stdio.h>

FILE *open_template(const char *user_template_name) {
    char path[512];
    snprintf(path, sizeof path, "/var/www/templates/%s", user_template_name);
    // GOLD: CWE-022
    return fopen(path, "rb");
}
