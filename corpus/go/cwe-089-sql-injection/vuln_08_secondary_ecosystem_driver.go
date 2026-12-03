// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Exec("SELECT " + acc)
}
