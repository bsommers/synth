// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"database/sql"
	"net/http"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + item.Q + "'")
}
