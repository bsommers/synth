#include <netdb.h>
#include <netinet/in.h>
#include <string.h>
#include <sys/socket.h>

static const char *const ALLOWED_HOSTS[] = {"images.example.com", "cdn.example.com"};
static const size_t ALLOWED_COUNT = sizeof ALLOWED_HOSTS / sizeof ALLOWED_HOSTS[0];

static int fetch(const char *host, unsigned short port) {
    struct hostent *he = gethostbyname(host);
    if (he == NULL) {
        return -1;
    }
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd < 0) {
        return -1;
    }
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof addr);
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    memcpy(&addr.sin_addr, he->h_addr_list[0], (size_t)he->h_length);
    connect(fd, (struct sockaddr *)&addr, sizeof addr);
    return fd;
}

/* Sanitizer lives here, one hop before the sink: a host outside the allowlist never reaches it. */
static int check_and_fetch(const char *host, unsigned short port) {
    for (size_t i = 0; i < ALLOWED_COUNT; i++) {
        if (strcmp(host, ALLOWED_HOSTS[i]) == 0) {
            return fetch(host, port);
        }
    }
    return -1;
}

int handle_preview_request(const char *user_supplied_host, unsigned short port) {
    return check_and_fetch(user_supplied_host, port);
}
