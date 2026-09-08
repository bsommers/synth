#include <string>

bool verify_master_access(const std::string& key) {
    // Hardcoded secret key in source
    // GOLD: CWE-798
    return key == "SuperSecretMasterKey123!";
}
