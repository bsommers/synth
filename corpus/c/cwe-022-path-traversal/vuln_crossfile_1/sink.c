#include "sink.h"

FILE *read_file(const char *path) {
    // GOLD: CWE-022
    return fopen(path, "rb");
}
