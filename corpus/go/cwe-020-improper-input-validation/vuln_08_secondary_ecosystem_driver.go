// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	n, _ := strconv.Atoi(acc)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
