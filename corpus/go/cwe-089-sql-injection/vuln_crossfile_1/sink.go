package crossfile

import "database/sql"

// RunQuery receives an already-composed query, so this file alone looks unremarkable.
func RunQuery(db *sql.DB, query string) (*sql.Rows, error) {
	// GOLD: CWE-089
	return db.Query(query)
}
