// phase10-generated
package vuln_07_closure_callback_capture

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		db, _ := sql.Open("sqlite3", ":memory:")
		// GOLD: CWE-089
		_, _ = db.Query("SELECT * FROM t WHERE n = '" + value + "'")
	}
	run(raw)
}
