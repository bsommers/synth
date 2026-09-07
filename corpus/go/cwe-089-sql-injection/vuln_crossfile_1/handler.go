package crossfile

import (
	"database/sql"
	"fmt"
)

// The tainted query is composed here and leaves for another file in the package.
func HandleProfileRequest(db *sql.DB, userID string) (*sql.Rows, error) {
	query := fmt.Sprintf("SELECT * FROM users WHERE id = %s", userID)
	return RunQuery(db, query)
}
