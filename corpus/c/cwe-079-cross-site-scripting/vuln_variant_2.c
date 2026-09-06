#include <stdio.h>

void write_profile_page(FILE *response, const char *bio) {
    // GOLD: CWE-079
    fprintf(response, "<div class=\"bio\">%s</div>", bio);
}
