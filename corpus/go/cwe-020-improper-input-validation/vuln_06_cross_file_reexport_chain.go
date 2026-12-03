// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"net/http"
	"strconv"
)

func entry(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	n, _ := strconv.Atoi(value)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
