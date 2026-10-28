package sharedstate

type AccountLedger struct {
	balances map[string]int
}

func NewAccountLedger() *AccountLedger {
	return &AccountLedger{balances: make(map[string]int)}
}

func (l *AccountLedger) Withdraw(account string, amount int) bool {
	if l.balances[account] >= amount {
		// GOLD: CWE-362
		l.balances[account] -= amount
		return true
	}
	return false
}
