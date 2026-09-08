#include <string>
#include <unistd.h>
#include <sys/wait.h>

static void safe_exec(const std::string& host) {
    pid_t pid = fork();
    if (pid == 0) {
        char* const argv[] = {
            const_cast<char*>("traceroute"),
            const_cast<char*>(host.c_str()),
            nullptr
        };
        execvp("traceroute", argv);
        _exit(1);
    }
    waitpid(pid, nullptr, 0);
}

static void prepare_and_run(const std::string& target_ip) {
    safe_exec(target_ip);
}

void trigger_network_diagnostic(const std::string& user_supplied_host) {
    prepare_and_run(user_supplied_host);
}
