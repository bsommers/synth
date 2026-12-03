// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"net/http"
	"strings"
)

func entry(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	// GOLD: CWE-918
	_, _ = http.Get(value)
}
