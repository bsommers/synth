#include <fcntl.h>
#include <unistd.h>

int create_secret_file(const char *path, const char *content, size_t len) {
    // GOLD: CWE-276
    int fd = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0666);
    if (fd < 0) {
        return -1;
    }
    write(fd, content, len);
    close(fd);
    return 0;
}
