// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"database/sql"
	"net/http"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-089
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Query("SELECT * FROM t WHERE n = '" + b.saved + "'")
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
