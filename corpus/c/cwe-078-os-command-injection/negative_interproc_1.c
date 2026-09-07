#include <ctype.h>
#include <sys/wait.h>
#include <unistd.h>

static int run_ping(const char *host) {
    pid_t pid = fork();
    if (pid < 0) {
        return -1;
    }
    if (pid == 0) {
        char *const argv[] = {"/bin/ping", "-c", "1", (char *)host, NULL};
        execv(argv[0], argv);
        _exit(127);
    }
    int status = 0;
    waitpid(pid, &status, 0);
    return status;
}

/* Sanitizer lives here, one hop before the sink: a host carrying shell metacharacters is rejected,
   and the value is passed as its own argv element rather than woven into a command string. */
static int validate_and_ping(const char *host) {
    for (const char *p = host; *p; p++) {
        if (!isalnum((unsigned char)*p) && *p != '.' && *p != '-') {
            return -1;
        }
    }
    return run_ping(host);
}

int handle_diagnostics_request(const char *host) {
    return validate_and_ping(host);
}
