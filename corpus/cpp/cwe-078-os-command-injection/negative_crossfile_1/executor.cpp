#include "executor.hpp"
#include <unistd.h>
#include <sys/wait.h>

void execute_system_task(const std::string& arg) {
    pid_t pid = fork();
    if (pid == 0) {
        char* const argv[] = {
            const_cast<char*>("nslookup"),
            const_cast<char*>(arg.c_str()),
            nullptr
        };
        execvp("nslookup", argv);
        _exit(1);
    }
    waitpid(pid, nullptr, 0);
}
