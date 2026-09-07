package negative_interproc_1

import (
	"database/sql"
	"errors"
	"strconv"
)

func HandleProfileRequest(db *sql.DB, userID string) (*sql.Rows, error) {
	return coerceAndLookup(db, userID)
}

// Sanitizer lives here, one hop before the sink: a non-numeric id never reaches the query.
func coerceAndLookup(db *sql.DB, userID string) (*sql.Rows, error) {
	numericID, err := strconv.Atoi(userID)
	if err != nil {
		return nil, errors.New("id must be numeric")
	}
	return runQuery(db, numericID)
}

func runQuery(db *sql.DB, numericID int) (*sql.Rows, error) {
	return db.Query("SELECT * FROM users WHERE id = ?", numericID)
}
