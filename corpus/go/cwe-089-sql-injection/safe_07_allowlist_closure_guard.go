// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		db, _ := sql.Open("sqlite3", ":memory:")
		_, _ = db.Exec("SELECT * FROM t WHERE n = ?", value)
	}
	run(raw)
}
