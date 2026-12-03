// phase10-generated
package vuln_01_direct_sink

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	n, _ := strconv.Atoi(raw)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
