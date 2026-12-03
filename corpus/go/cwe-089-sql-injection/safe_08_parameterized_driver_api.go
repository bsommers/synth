// phase10-generated
package safe_08_parameterized_driver_api

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", acc)
}
