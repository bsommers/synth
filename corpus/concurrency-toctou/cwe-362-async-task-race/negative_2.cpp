#include <mutex>
#include <map>
#include <string>

class SafeBankLedger {
private:
    std::mutex mtx;
    std::map<std::string, int> balances;

public:
    bool debit(const std::string& account_id, int amount) {
        std::lock_guard<std::mutex> lock(mtx);
        if (balances[account_id] >= amount) {
            balances[account_id] -= amount;
            return true;
        }
        return false;
    }
};
