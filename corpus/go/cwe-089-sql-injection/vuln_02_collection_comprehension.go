// phase10-generated
package vuln_02_collection_comprehension

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-089
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + acc + "'")
}
