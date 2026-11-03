package negative_2

import (
	"context"
	"database/sql"
	"strconv"
)

var allowedOrderCols = map[string]string{
	"created": "created_at",
	"name":    "display_name",
}

func ListActiveUsers(ctx context.Context, db *sql.DB, rawOrgID, sortKey string) (*sql.Rows, error) {
	orgID, err := strconv.ParseInt(rawOrgID, 10, 64)
	if err != nil {
		return nil, err
	}
	col, ok := allowedOrderCols[sortKey]
	if !ok {
		col = "created_at"
	}
	query := "SELECT id, display_name FROM users WHERE org_id = $1 ORDER BY " + col + " DESC"
	return db.QueryContext(ctx, query, orgID)
}
