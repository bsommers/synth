#include <stdio.h>
#include <unistd.h>
#include <fcntl.h>

int write_log_file_safe(const char *filepath, const char *data) {
    int fd = open(filepath, O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (fd < 0) {
        return -1;
    }
    FILE *fp = fdopen(fd, "w");
    if (!fp) {
        close(fd);
        return -1;
    }
    fputs(data, fp);
    fclose(fp);
    return 0;
}
