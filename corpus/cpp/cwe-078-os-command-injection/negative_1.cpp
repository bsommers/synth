#include <string>
#include <vector>
#include <unistd.h>
#include <sys/wait.h>

void run_backup(const std::string& directory) {
    pid_t pid = fork();
    if (pid == 0) {
        char* const argv[] = {
            const_cast<char*>("tar"),
            const_cast<char*>("-czf"),
            const_cast<char*>("backup.tar.gz"),
            const_cast<char*>(directory.c_str()),
            nullptr
        };
        execvp("tar", argv);
        _exit(1);
    }
    waitpid(pid, nullptr, 0);
}
