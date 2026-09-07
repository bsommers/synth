package vuln_interproc_1

import (
	"database/sql"
	"fmt"
)

// HandleProfileRequest is the entry point; the tainted id travels two hops to the sink.
func HandleProfileRequest(db *sql.DB, userID string) (*sql.Rows, error) {
	// SOURCE: CWE-089
	return lookup(db, userID)
}

func lookup(db *sql.DB, userID string) (*sql.Rows, error) {
	return runQuery(db, fmt.Sprintf("SELECT * FROM users WHERE id = %s", userID))
}

func runQuery(db *sql.DB, query string) (*sql.Rows, error) {
	// GOLD: CWE-089
	return db.Query(query)
}
