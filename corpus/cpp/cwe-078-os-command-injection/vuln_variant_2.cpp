#include <string>
#include <cstdio>

void ping_host(const std::string& host) {
    std::string cmd = "ping -c 1 " + host;
    // GOLD: CWE-078
    FILE* fp = popen(cmd.c_str(), "r");
    if (fp) pclose(fp);
}
