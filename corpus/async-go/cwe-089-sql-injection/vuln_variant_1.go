package vuln_variant_1

import (
	"database/sql"
	"fmt"
)

// AsyncQueryUser dispatches an asynchronous database query inside a goroutine closure.
func AsyncQueryUser(db *sql.DB, userID string) <-chan error {
	errChan := make(chan error, 1)
	go func() {
		defer close(errChan)
		query := fmt.Sprintf("SELECT * FROM users WHERE id = %s", userID)
		// GOLD: CWE-089
		_, err := db.Query(query)
		errChan <- err
	}()
	return errChan
}
