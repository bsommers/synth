package sharedstate

import "sync"

type SafeAccountLedger struct {
	mu       sync.Mutex
	balances map[string]int
}

func NewSafeAccountLedger() *SafeAccountLedger {
	return &SafeAccountLedger{balances: make(map[string]int)}
}

func (l *SafeAccountLedger) Withdraw(account string, amount int) bool {
	l.mu.Lock()
	defer l.mu.Unlock()

	if l.balances[account] >= amount {
		l.balances[account] -= amount
		return true
	}
	return false
}
