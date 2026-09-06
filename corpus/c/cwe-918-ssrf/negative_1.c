#include <netdb.h>
#include <netinet/in.h>
#include <sys/socket.h>
#include <string.h>

static const char *const ALLOWED_HOSTS[] = { "images.example.com", "cdn.example.com" };
static const size_t ALLOWED_COUNT = sizeof ALLOWED_HOSTS / sizeof ALLOWED_HOSTS[0];

static int host_allowed(const char *host) {
    for (size_t i = 0; i < ALLOWED_COUNT; i++) {
        if (strcmp(host, ALLOWED_HOSTS[i]) == 0) {
            return 1;
        }
    }
    return 0;
}

int fetch_preview(const char *user_supplied_host, unsigned short port) {
    if (!host_allowed(user_supplied_host)) {
        return -1;
    }
    struct hostent *he = gethostbyname(user_supplied_host);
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
