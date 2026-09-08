#include <string>
#include <cstdlib>

void run_backup(const std::string& directory) {
    std::string cmd = "tar -czf backup.tar.gz " + directory;
    // GOLD: CWE-078
    std::system(cmd.c_str());
}
