#include <netdb.h>
#include <stddef.h>
#include <string.h>
#include <sys/socket.h>

int deliver_webhook(const char *user_supplied_host, const char *user_supplied_port) {
    struct addrinfo hints;
    struct addrinfo *result = NULL;
    memset(&hints, 0, sizeof hints);
    hints.ai_family = AF_INET;
    hints.ai_socktype = SOCK_STREAM;
    // GOLD: CWE-918
    if (getaddrinfo(user_supplied_host, user_supplied_port, &hints, &result) != 0) {
        return -1;
    }
    int fd = socket(result->ai_family, result->ai_socktype, result->ai_protocol);
    if (fd >= 0) {
        connect(fd, result->ai_addr, result->ai_addrlen);
    }
    freeaddrinfo(result);
    return fd;
}
