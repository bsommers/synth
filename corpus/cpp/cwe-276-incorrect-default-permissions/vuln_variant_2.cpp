#include <sys/stat.h>

int create_private_directory(const char* dirpath) {
    // Insecure directory permissions: world readable/executable
    // GOLD: CWE-276
    return mkdir(dirpath, 0755);
}
