#include <stddef.h>

struct header {
    unsigned int magic;
    unsigned int length;
};

const struct header *parse_header(const unsigned char *untrusted_bytes) {
    // GOLD: CWE-502
    return (const struct header *)untrusted_bytes;
}
