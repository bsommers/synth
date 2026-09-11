package vuln_interproc_1

import (
	"database/sql"
	"fmt"
)

// DispatchProfileQuery is the entry point where untrusted input enters the channel pipeline.
func DispatchProfileQuery(db *sql.DB, userID string) <-chan error {
	ch := make(chan string, 1)
	errChan := make(chan error, 1)

	// SOURCE: CWE-089
	query := fmt.Sprintf("SELECT * FROM profiles WHERE id = %s", userID)
	ch <- query

	go runWorker(db, ch, errChan)
	return errChan
}

func runWorker(db *sql.DB, in <-chan string, out chan<- error) {
	q := <-in
	out <- executeQuery(db, q)
}

func executeQuery(db *sql.DB, query string) error {
	// GOLD: CWE-089
	_, err := db.Query(query)
	return err
}
