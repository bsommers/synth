// phase10-generated
package vuln_01_direct_sink

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + raw + "'")
}
