// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"database/sql"
	"net/http"
)

func entry(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + value + "'")
}
