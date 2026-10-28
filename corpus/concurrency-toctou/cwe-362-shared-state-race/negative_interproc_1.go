package sharedstate

import "sync"

type SafeWalletManager struct {
	mu      sync.Mutex
	wallets map[string]int
}

func (w *SafeWalletManager) applyDebit(id string, amount int) {
	w.wallets[id] -= amount
}

func (w *SafeWalletManager) ProcessTransaction(id string, cost int) bool {
	w.mu.Lock()
	defer w.mu.Unlock()

	available := w.wallets[id]
	if available >= cost {
		w.applyDebit(id, cost)
		return true
	}
	return false
}
