/* Ordinary negative: no shell is involved at all. The host is passed as a distinct
   element of a fixed argument vector, so shell metacharacters in it are inert. */
#include <unistd.h>
#include <sys/wait.h>

int ping_host(const char *host) {
    pid_t pid = fork();
    if (pid < 0) {
        return -1;
    }
    if (pid == 0) {
        char *const argv[] = { "/bin/ping", "-c", "1", (char *)host, NULL };
        execv(argv[0], argv);
        _exit(127);
    }
    int status = 0;
    waitpid(pid, &status, 0);
    return status;
}
