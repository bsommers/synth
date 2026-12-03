// phase10-generated
package safe_05_validated_dto_validator

import (
	"database/sql"
	"net/http"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", item.Q)
}
