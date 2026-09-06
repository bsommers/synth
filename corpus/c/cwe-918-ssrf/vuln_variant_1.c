#include <netdb.h>
#include <netinet/in.h>
#include <sys/socket.h>
#include <string.h>

int fetch_preview(const char *user_supplied_host, unsigned short port) {
    // GOLD: CWE-918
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
