// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"net/http"
	"strconv"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	n, _ := strconv.Atoi(item.Q)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
