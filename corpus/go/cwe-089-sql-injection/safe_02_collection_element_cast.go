// phase10-generated
package safe_02_collection_element_cast

import (
	"database/sql"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", acc)
}
