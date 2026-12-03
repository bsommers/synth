// phase10-generated
package vuln_02_collection_comprehension

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	n, _ := strconv.Atoi(acc)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
