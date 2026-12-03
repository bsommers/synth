// phase10-generated
package safe_06_cross_file_sanitizer_wrapper

import (
	"database/sql"
	"net/http"
)

func entry(r *http.Request) {
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", value)
}
