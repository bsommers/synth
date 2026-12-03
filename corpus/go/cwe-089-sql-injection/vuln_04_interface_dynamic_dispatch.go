// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"database/sql"
	"net/http"
)

func run(value string) {
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + value + "'")
}
func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
