// phase10-generated
package safe_01_direct_sanitizer

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", raw)
}
