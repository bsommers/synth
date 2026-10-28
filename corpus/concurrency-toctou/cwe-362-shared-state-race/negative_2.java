package sharedstate;

import java.util.HashMap;
import java.util.Map;

class SafeAccountService {
    private final Map<String, Integer> balances = new HashMap<>();

    synchronized void deposit(String account, int amount) {
        balances.put(account, amount);
    }

    synchronized boolean transfer(String fromAccount, String toAccount, int amount) {
        int currentBalance = balances.getOrDefault(fromAccount, 0);
        if (currentBalance >= amount) {
            balances.put(fromAccount, currentBalance - amount);
            balances.put(toAccount, balances.getOrDefault(toAccount, 0) + amount);
            return true;
        }
        return false;
    }
}
