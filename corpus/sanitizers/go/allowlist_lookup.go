package sanitizers

import (
	"database/sql"
	"errors"
)

var allowedTables = map[string]bool{"users": true, "products": true, "orders": true}

func HandleQuery(db *sql.DB, rawTable string) (*sql.Rows, error) {
	// Sanitizer Guard: Strict allowlist lookup
	if !allowedTables[rawTable] {
		return nil, errors.New("forbidden table")
	}
	// Dangerous sink: dynamic query concatenation
	return db.Query("SELECT * FROM " + rawTable)
}
