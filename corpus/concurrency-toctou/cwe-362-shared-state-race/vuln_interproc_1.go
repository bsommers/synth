package sharedstate

type WalletManager struct {
	wallets map[string]int
}

func (w *WalletManager) applyDebit(id string, amount int) {
	// GOLD: CWE-362
	w.wallets[id] -= amount
}

func (w *WalletManager) ProcessTransaction(id string, cost int) bool {
	// SOURCE: CWE-362
	available := w.wallets[id]
	if available >= cost {
		w.applyDebit(id, cost)
		return true
	}
	return false
}
