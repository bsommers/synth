// phase10-generated
package safe_03_constructor_guard_clause

import (
	"database/sql"
	"net/http"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", b.saved)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
