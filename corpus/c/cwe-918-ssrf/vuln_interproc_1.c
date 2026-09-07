#include <netdb.h>
#include <netinet/in.h>
#include <string.h>
#include <sys/socket.h>

static int fetch(const char *host, unsigned short port) {
    // GOLD: CWE-918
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

static int build_preview(const char *target, unsigned short port) {
    return fetch(target, port);
}

int handle_preview_request(const char *user_supplied_host, unsigned short port) {
    // SOURCE: CWE-918
    return build_preview(user_supplied_host, port);
}
