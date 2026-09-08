#include <fcntl.h>
#include <sys/stat.h>

int create_session_cache(const char* filepath) {
    // Insecure file creation permissions: world readable/writable
    // GOLD: CWE-276
    return open(filepath, O_CREAT | O_WRONLY, 0777);
}
