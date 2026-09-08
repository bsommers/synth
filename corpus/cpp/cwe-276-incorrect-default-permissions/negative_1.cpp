#include <fcntl.h>
#include <sys/stat.h>

int create_session_cache(const char* filepath) {
    return open(filepath, O_CREAT | O_WRONLY, 0600);
}
