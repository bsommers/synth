package vuln_variant_3

import (
	"context"
	"database/sql"
	"fmt"
)

type QueryTask struct {
	AccountID string
}

// ProcessQueryWithSelect demonstrates asynchronous query multiplexing via select.
func ProcessQueryWithSelect(ctx context.Context, db *sql.DB, tasks <-chan QueryTask) error {
	select {
	case task := <-tasks:
		query := fmt.Sprintf("SELECT balance FROM accounts WHERE id = %s", task.AccountID)
		// GOLD: CWE-089
		_, err := db.Query(query)
		return err
	case <-ctx.Done():
		return ctx.Err()
	}
}
