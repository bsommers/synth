#include <mutex>
#include <map>
#include <string>

class BankLedger {
private:
    std::map<std::string, int> balances;

public:
    bool debit(const std::string& account_id, int amount) {
        if (balances[account_id] >= amount) {
            // GOLD: CWE-362
            balances[account_id] -= amount;
            return true;
        }
        return false;
    }
};
