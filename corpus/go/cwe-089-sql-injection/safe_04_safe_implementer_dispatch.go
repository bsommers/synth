// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"database/sql"
	"net/http"
)

func run(value string) {
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", value)
}
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
